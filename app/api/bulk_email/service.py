from app.models import BulkJob, EmailJob
from app.api.bulk_email.tasks import send_email_task

async def submit_bulk_email(payload):
    bulk = await BulkJob.create(total=len(payload.emails))
    for email in payload.emails:
        email_row = await EmailJob.create(
            bulk=bulk,
            to_email=email.to_email,
            subject=email.subject,
            body=email.body,
        )

        send_email_task.apply_async(
            args=[email_row.id],
            queue="email_send",
        )

    return {
        "bulk_id": bulk.id,
        "total": bulk.total,
        "message": "Emails queued successfully",
    }