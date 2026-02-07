from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "bulkjob" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "total" INT NOT NULL,
    "completed" INT NOT NULL DEFAULT 0,
    "failed" INT NOT NULL DEFAULT 0,
    "status" VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    "created_at" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS "emailjob" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "to_email" VARCHAR(255) NOT NULL,
    "subject" VARCHAR(255) NOT NULL,
    "body" TEXT NOT NULL,
    "status" VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    "retry_count" INT NOT NULL DEFAULT 0,
    "error" TEXT,
    "bulk_id" INT NOT NULL REFERENCES "bulkjob" ("id") ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSON NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztmVtP4kAUgP8K6ZMmrEG8Zt8KouIFjHZ3jcY003YolekMTqerjeG/78zQO20X1khg5Y"
    "2eS+ecbzqcc9p3xSUWRN5Oy0ejC2Io32vvCgYu5D/yqnpNAeNxohACBgwkbQ1u9BwaGR6j"
    "wGRcPADIg1xkQc+kzpg5BHMp9hESQmJyQwfbicjHzosPdUZsyIaQcsXjExc72IJv0Isuxy"
    "N94EBkZYJ1LLG2lOssGEtZF7NTaShWM3STIN/FifE4YEOCY2sHMyG1IYYUMChuz6gvwhfR"
    "hYlGGU0jTUymIaZ8LDgAPmKpdOdkYBIs+PFoPJmgLVb51tzdP9o/3jvcP+YmMpJYcjSZpp"
    "fkPnWUBHqaMpF6wMDUQmJMuDHCAFoAXWz/d3oRqyp8kSDhlzwzqwQwAWYSd4ygyHB+aBmf"
    "5YFrrA61AXDQQsgShy/Jy2OA+d4sr/YQ0GJgiUcOGA/zs4ApN53eSbd3pnwAnAvedASxzY"
    "b8cq9RQemnets+V2+39hrbYkHCi8y0+PRCTVOqcseVQpG0DtgszBOuYY4LSw5txjMH1Qpd"
    "d6IfK/rnx3Ow+hgFYWGqoKt1rzt3mnp9IzJxPe8FSUSq1hGappQGOenWYW4n4pvUfnW185"
    "q4rD30ex1JkHjMpnLFxE57UERMwGdEx+RVB1aqhkbSCMxEVP/BKFXHhMAA5ugVUEvPaJIn"
    "ALr8r6TgKLVCv9PLW4iAJDu7z2EP1BH3CJug1dvlSfToRtJotwUe0iRlwGZVbtPNSwAGto"
    "xarC1WyiMpaBnTuMp7Rrkxm6ZxLZtGXW7eIvUp7bO8CvVBjpni1Dw4mKM6cavS8iR1uULv"
    "G8/QLChOFZU+cdmAjEEaxApmKWrwreQ4R/brgrCqdHfutUzVjkBtXav325nKfdXvnUXmKb"
    "Dtq35r04F+TgdKIaMBx+TjglNeWm1yXl9yCIKUErrImY4d/ukBDIvwf3ymxVs6faGmJ+Xx"
    "lV74zAwaWYazAE8JhY6NL2EgOXZ5RACbsHyiSL1VXT2EZQMFF1PwGjfS6aeDZ8jzgmxaI9"
    "S7tnrSUSbl89lnjiYqpI45VAoGk1BTrxpLQGKzGUpW7FzWK4aS35B64RA/b8eSclmXNnAJ"
    "nbQ4GgtADM3XE+BuY55+j1uVApS6/CcCzGBRt3dx1++VfSGIXXIgf2Ce4KPlmKxeQ47Hnl"
    "YTawVFkXV1K5PvWurZt4XiBq2iqrzM8jL5A6KESc4="
)
