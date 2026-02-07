from tortoise import models, fields

class BulkJob(models.Model):
    id = fields.IntField(pk=True)
    total = fields.IntField()
    completed = fields.IntField(default=0)
    failed = fields.IntField(default=0)
    status = fields.CharField(max_length=30, default="PENDING")
    created_at = fields.DatetimeField(auto_now_add=True)

class EmailJob(models.Model):
    id = fields.IntField(pk=True)
    bulk = fields.ForeignKeyField("models.BulkJob", related_name="emails")
    to_email = fields.CharField(max_length=255)
    subject = fields.CharField(max_length=255)
    body = fields.TextField()
    status = fields.CharField(max_length=30, default="PENDING")
    retry_count = fields.IntField(default=0)
    error = fields.TextField(null=True)
