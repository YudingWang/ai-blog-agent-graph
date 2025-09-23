# SDK Integration Layer (Adapters)

This repo adds an SDK adapter layer to keep vendor SDKs (OpenAI, Sentry, S3, analytics)
isolated from business logic. Benefits:
- **Decoupling**: swap vendors with minimal code changes.
- **Testability**: mock adapters in unit tests; no network calls.
- **Security**: secrets live in environment variables, not code.
- **Onboarding**: one place to learn how SDKs are used.
- **Observability**: enable/disable features by env per deployment.

## Files
- `app/config.py` – central typed settings (Pydantic + dotenv).
- `app/adapters/monitoring.py` – Sentry initialization (fail-soft).
- `app/adapters/llm.py` – OpenAI client (native) or LangChain wrapper.
- `app/adapters/storage.py` – S3-compatible client and simple `upload_bytes`.
- `app/adapters/analytics.py` – PostHog analytics helper.
- `examples/demo_sdk.py` – sanity check script.

## Environment
Provide a `.env` (not committed) or real environment variables:

```env
ENV=dev

# Sentry
SENTRY_DSN=

# OpenAI
OPENAI_API_KEY=
OPENAI_BASE_URL=

# S3 (optional)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_DEFAULT_REGION=ap-east-1
AWS_S3_BUCKET=

# PostHog (optional)
POSTHOG_KEY=
POSTHOG_HOST=https://app.posthog.com
```

## Run the demo
```bash
pip install -r requirements.txt
# if missing, add: openai sentry-sdk boto3 posthog
export OPENAI_API_KEY=sk-...

python -m examples.demo_sdk
```

## How to use in your app
1. Call `init_monitoring()` as early as possible in your entry point.
2. Use `get_openai_client()` or `get_langchain_chat()` in services;
   never spread raw SDK config across modules.
3. Use `upload_bytes()` to write files to object storage.
4. Emit important events via `analytics.capture()`.

## Why this helps teams
- **Clear contracts**: business code depends on adapters, not on the SDK.
- **Faster reviews**: SDK usage is centralized; easier to audit.
- **Vendor flexibility**: switch OpenAI→Azure/OpenRouter, S3→R2/OSS by editing one module.
- **Less risk**: errors in SDK init won't crash the app; we fail-soft and log.
```
