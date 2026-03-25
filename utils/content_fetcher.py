from __future__ import annotations

from datetime import datetime, timezone


def fetch_content() -> list[dict]:
    fixed_last_updated = datetime(2024, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
    return [
        {
            'title': 'Python automation in finance',
            'source': 'mock',
            'body': 'A quick look at automation workflows using Python and Django.',
            'external_id': 'mock-001',
            'last_updated': fixed_last_updated,
        },
        {
            'title': 'Django security updates',
            'source': 'mock',
            'body': 'A list of recent Django patches and guidance for upgrades.',
            'external_id': 'mock-002',
            'last_updated': fixed_last_updated,
        },
        {
            'title': 'Weekly engineering roundup',
            'source': 'mock',
            'body': 'This issue mentions automation and monitoring best practices.',
            'external_id': 'mock-003',
            'last_updated': fixed_last_updated,
        },
    ]
