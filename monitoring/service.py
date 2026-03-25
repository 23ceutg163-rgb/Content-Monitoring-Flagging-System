from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from django.db import transaction
from django.utils import timezone

from .models import ContentItem, Flag, Keyword
from utils.content_fetcher import fetch_content


@dataclass
class ScanResult:
    content_items_processed: int
    flags_created: int
    flags_updated: int
    flags_suppressed: int


class MatchingEngine:
    @staticmethod
    def calculate_score(keyword: str, title: str, body: str) -> int:
        keyword_value = keyword.strip().lower()
        title_value = (title or '').lower()
        body_value = (body or '').lower()

        if not keyword_value:
            return 0

        if title_value == keyword_value:
            return 100
        if keyword_value in title_value:
            return 70
        if keyword_value in body_value:
            return 40
        return 0


class SuppressionLogic:
    @staticmethod
    def should_suppress(flag: Flag, content_item: ContentItem) -> bool:
        return (
            flag.status == Flag.STATUS_IRRELEVANT
            and content_item.last_updated <= flag.content_last_updated_at_flag_time
        )


class ScanService:
    def __init__(self, keywords: Iterable[Keyword] | None = None) -> None:
        self.keywords = list(keywords) if keywords is not None else list(Keyword.objects.all())

    @transaction.atomic
    def scan(self) -> ScanResult:
        content_items_processed = 0
        flags_created = 0
        flags_updated = 0
        flags_suppressed = 0

        for item in fetch_content():
            content_item = self._upsert_content_item(item)
            content_items_processed += 1

            for keyword in self.keywords:
                score = MatchingEngine.calculate_score(keyword.name, content_item.title, content_item.body)
                if score == 0:
                    continue

                flag, created = Flag.objects.get_or_create(
                    keyword=keyword,
                    content_item=content_item,
                    defaults={
                        'score': score,
                        'status': Flag.STATUS_PENDING,
                        'content_last_updated_at_flag_time': content_item.last_updated,
                    },
                )

                if created:
                    flags_created += 1
                    continue

                if SuppressionLogic.should_suppress(flag, content_item):
                    flags_suppressed += 1
                    continue

                flag.score = score
                flag.status = Flag.STATUS_PENDING
                flag.content_last_updated_at_flag_time = content_item.last_updated
                flag.reviewed_at = None
                flag.save(update_fields=['score', 'status', 'content_last_updated_at_flag_time', 'reviewed_at', 'updated_at'])
                flags_updated += 1

        return ScanResult(
            content_items_processed=content_items_processed,
            flags_created=flags_created,
            flags_updated=flags_updated,
            flags_suppressed=flags_suppressed,
        )

    def _upsert_content_item(self, item: dict) -> ContentItem:
        defaults = {
            'title': item['title'],
            'body': item['body'],
            'last_updated': item['last_updated'],
            'imported_at': timezone.now(),
        }

        external_id = item.get('external_id')
        source = item['source']

        if external_id:
            content_item, _ = ContentItem.objects.update_or_create(
                source=source,
                external_id=external_id,
                defaults=defaults,
            )
            return content_item

        content_item, _ = ContentItem.objects.update_or_create(
            source=source,
            title=item['title'],
            body=item['body'],
            defaults=defaults,
        )
        return content_item
