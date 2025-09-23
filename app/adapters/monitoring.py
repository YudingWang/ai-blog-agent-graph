def init_monitoring():
    """Initialize Sentry monitoring if SENTRY_DSN is provided."""
    try:
        from app.config import settings
        dsn = settings.sentry_dsn
        if not dsn:
            return
        import sentry_sdk
        sentry_sdk.init(
            dsn=dsn,
            traces_sample_rate=0.1,
            profiles_sample_rate=0.1,
            environment=settings.env,
        )
    except Exception as e:
        # Fail soft; monitoring must not block boot.
        print(f"[monitoring] init skipped: {e}")
