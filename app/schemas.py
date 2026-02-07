from pydantic import BaseModel
from typing import List


class EmailItem(BaseModel):
    to_email: str
    subject: str
    body: str


class BulkEmailRequest(BaseModel):
    emails: List[EmailItem]
