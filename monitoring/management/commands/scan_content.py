from django.core.management.base import BaseCommand

from monitoring.service import ScanService


class Command(BaseCommand):
    help = 'Fetches content and generates flags based on keyword matching.'

    def handle(self, *args, **options):
        result = ScanService().scan()
        self.stdout.write(
            self.style.SUCCESS(
                "Processed {items} content items. Created {created}, updated {updated}, suppressed {suppressed} flags.".format(
                    items=result.content_items_processed,
                    created=result.flags_created,
                    updated=result.flags_updated,
                    suppressed=result.flags_suppressed,
                )
            )
        )
