# AI Blog Agent SDK

This SDK provides a convenient way to interact with the core services of the AI Blog Agent, including Large Language Models (LLMs), analytics, monitoring, and object storage.

## Installation

Before installing, ensure you have Python 3.9+ and pip installed.

Clone the repository and navigate to the project's root directory. Then, run the following command to install the package in editable mode, which is useful for development:

```bash
pip install -e .
```

This command installs the package and its dependencies, which are listed in `setup.py`.

## Configuration

The SDK relies on environment variables for configuration, such as API keys and other settings. Create a `.env` file in the root of your project and add the necessary variables.

Here is an example of what your `.env` file should look like:

```env
# OpenAI
OPENAI_API_KEY="sk-..."
OPENAI_BASE_URL="https://api.openai.com/v1" # Or a custom one

# Monitoring (Optional)
SENTRY_DSN="your-sentry-dsn"

# Analytics (Optional)
POSTHOG_KEY="your-posthog-key"
POSTHOG_HOST="https://app.posthog.com"

# Object Storage (S3-compatible, Optional)
AWS_ACCESS_KEY_ID="your-aws-access-key-id"
AWS_SECRET_ACCESS_KEY="your-aws-secret-key"
AWS_DEFAULT_REGION="your-aws-region"
AWS_S3_BUCKET="your-s3-bucket-name"
```

The SDK will automatically load these variables when its modules are imported.

## Usage

The SDK is organized into several adapters, each responsible for a specific service.

### 1. LLM Adapter

The LLM adapter provides a simple interface for text generation.

```python
from app.adapters.llm import demo_completion

# Generate text using the configured LLM
prompt = "Write a short story about a robot who discovers music."
story = demo_completion(prompt)

print(story)
```

### 2. Analytics Adapter

The analytics adapter allows you to capture custom events. This is useful for tracking how the SDK is being used.

```python
from app.adapters.analytics import analytics

# Capture an event
analytics.capture(
    distinct_id="user-123",
    event="article_generated",
    properties={
        "word_count": 500,
        "topic": "AI"
    }
)

print("Analytics event sent.")
```

### 3. Monitoring Adapter

The monitoring adapter initializes Sentry for error tracking. It's best to call this at the beginning of your application's lifecycle.

```python
from app.adapters.monitoring import init_monitoring

# Initialize Sentry
init_monitoring()

print("Monitoring initialized. Errors will now be reported to Sentry.")
```

### 4. Storage Adapter

The storage adapter provides an interface for interacting with an S3-compatible object storage service.

```python
from app.adapters.storage import Storage

# Initialize the storage client
storage = Storage()

# Upload a file
file_path = "path/to/your/local/file.txt"
object_name = "remote/path/in/bucket/file.txt"

storage.upload_file(file_path, object_name)
print(f"File {file_path} uploaded to {object_name}.")

# Get a public URL for the uploaded file
public_url = storage.get_public_url(object_name)
print(f"Public URL: {public_url}")
```

## Putting It All Together

Here is a complete example that demonstrates how to use all the adapters in a single script.

```python
# main.py
from app.adapters.llm import demo_completion
from app.adapters.analytics import analytics
from app.adapters.monitoring import init_monitoring
from app.adapters.storage import Storage
import os

def run_demo():
    # 1. Initialize monitoring
    init_monitoring()
    print("SDK Demo: Monitoring initialized.")

    # 2. Use the LLM adapter
    print("SDK Demo: Generating text...")
    generated_text = demo_completion("Say hello in ten different languages.")
    print("LLM Output:\n", generated_text)

    # 3. Use the storage adapter to save the output
    storage = Storage()
    file_content = generated_text.encode('utf-8')
    file_name = "hello_languages.txt"
    
    # Create a temporary file to upload
    with open(file_name, "wb") as f:
        f.write(file_content)

    storage.upload_file(file_name, file_name)
    public_url = storage.get_public_url(file_name)
    print(f"SDK Demo: Text saved to storage. URL: {public_url}")

    # Clean up the local file
    os.remove(file_name)

    # 4. Use the analytics adapter to log the event
    analytics.capture(
        distinct_id="sdk-demo-user",
        event="demo_completed",
        properties={"file_url": public_url}
    )
    print("SDK Demo: Analytics event sent.")
    print("SDK Demo finished.")

if __name__ == "__main__":
    run_demo()

```
To run this example, save it as `main.py` and execute `python main.py` in your terminal, ensuring your `.env` file is present and correctly configured.
