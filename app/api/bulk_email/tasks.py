# import asyncio
# from app.celery_app import celery_app
# from tortoise import Tortoise
# from app.models import EmailJob

# # Single Celery task
# @celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=5, retry_kwargs={"max_retries": 3})
# def send_email_task(self, email_job_id: int):
#     """
#     Celery task to send email.
#     Initializes Tortoise ORM before sending.
#     """
#     # Initialize Tortoise ORM
#     asyncio.run(Tortoise.init(
#         config={
#             "connections": {"default": "sqlite://db.sqlite3"},  # Or your actual DB URL
#             "apps": {
#                 "models": {
#                     "models": ["app.models"],
#                     "default_connection": "default"
#                 }
#             }
#         }
#     ))
#     # Generate schemas if needed (only for dev/POC)
#     # asyncio.run(Tortoise.generate_schemas())

#     # Call the async email sending function
#     asyncio.run(_send(email_job_id))


# async def _send(email_job_id: int):
#     """
#     Actual async function that sends the email.
#     """
#     job = await EmailJob.get(id=email_job_id).select_related("bulk")
#     print(f"Sending email to {job.to_email}")
#     # Here you can implement your actual sending logic

# app/api/bulk_email/tasks.py
import asyncio
from app.celery_app import celery_app
from tortoise import Tortoise

@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=5, retry_kwargs={"max_retries": 3})
def send_email_task(self, email_data: dict):
    """
    Celery task to send a single email.
    Initializes Tortoise ORM once per worker.
    """
    # Initialize Tortoise ORM (only for POC or first run)
    asyncio.run(Tortoise.init(
        config={
            "connections": {"default": "sqlite://db.sqlite3"},
            "apps": {
                "models": {
                    "models": ["app.models"],
                    "default_connection": "default"
                }
            }
        }
    ))

    # Call the async sending function
    asyncio.run(_send(email_data))


async def _send(email_data: dict):
    """
    Simulate sending email.
    """
    print(f"Sending email to {email_data['to_email']} with subject '{email_data['subject']}'")
    # Implement actual sending logic here
