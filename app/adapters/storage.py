from app.config import settings

def get_s3():
    """Return a boto3 S3 client. Compatible with AWS S3 and S3-like vendors."""
    try:
        import boto3
    except Exception as e:
        raise RuntimeError("boto3 not installed. `pip install boto3`") from e

    return boto3.client(
        "s3",
        region_name=settings.aws_region,
        aws_access_key_id=settings.aws_access_key_id,
        aws_secret_access_key=settings.aws_secret_access_key,
    )

def upload_bytes(key: str, data: bytes, content_type: str = "application/octet-stream"):
    s3 = get_s3()
    if not settings.s3_bucket:
        raise RuntimeError("AWS_S3_BUCKET is not configured")
    s3.put_object(Bucket=settings.s3_bucket, Key=key, Body=data, ContentType=content_type)
    return f"s3://{settings.s3_bucket}/{key}"
