from fastapi import APIRouter
from app.schemas import BulkEmailRequest
from app.api.bulk_email.service import submit_bulk_email
from app.api.bulk_email.tasks import send_email_task


router = APIRouter(prefix="/bulk-email", tags=["Bulk Email"])
@router.post("/")
async def create_bulk_email(payload: BulkEmailRequest):
    return await submit_bulk_email(payload)


@router.post("/send-bulk-emails")
def send_bulk_emails():
    # Generate 50 test emails
    emails_payload = {
        "emails": [
            {
                "to_email": f"user{i}@example.com",
                "subject": f"Subject {i}",
                "body": f"Hi User {i}, this is test email {i}."
            }
            for i in range(1, 1000)
        ]
    }

    # Trigger Celery tasks for each email
    for email in emails_payload["emails"]:
        send_email_task.delay(email)  # sends each email asynchronously

    return {"status": "Emails queued!"}