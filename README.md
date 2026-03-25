# Content Monitoring & Flagging System

Backend take-home assignment implementation using Django and Django REST Framework.

## Setup

1. Create a virtual environment (optional if you already have one).
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Apply migrations:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
4. Run the server:
   - `python manage.py runserver`
5. (Optional) Run a scan from the CLI:
   - `python manage.py scan_content`

## API Endpoints

- `POST /api/keywords/` - create keyword
- `GET /api/keywords/` - list keywords
- `POST /api/scan/` - trigger scan
- `GET /api/flags/?status=pending` - list flags (optional status filter)
- `PATCH /api/flags/{id}/` - update flag status

## Notes

- Content source uses a mock dataset in `utils/content_fetcher.py`.
- Suppression logic skips irrelevant flags unless the content item changes.
