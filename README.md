# AI Blog Agent (LangGraph Edition)
 
This project is an automated agent designed to generate and publish blog articles based on a list of keywords. It uses the LangGraph library to create a robust, stateful workflow: **Pick Keyword → Generate Content → Publish to WordPress → Record Post**.

The agent is configurable, allowing for dry runs (local HTML preview) and direct publishing to a WordPress site.

## Features
 
-   **Stateful Workflow**: Built with LangGraph for a reliable and observable process.
-   **Batch Processing**: Can process a list of keywords from a CSV file. 
-   **WordPress Integration**: Publishes articles directly to WordPress, including metadata for SEO plugins like RankMath. 
-   **Dry Run Mode**: Allows you to preview the generated HTML locally without publishing. 
-   **Extensible**: The adapter pattern makes it easy to swap out services (e.g., change LLM provider).

## Getting Started

Follow these steps to set up and run the project on your local machine.

### 1. Installation

First, clone the repository and navigate into the project directory.

```bash
git clone https://github.com/YudingWang/ai-blog-agent-graph.git
cd ai-blog-agent-graph
```

Next, create a Python virtual environment. This keeps your project dependencies isolated.

```bash
python3 -m venv venv
source venv/bin/activate
```

Finally, install the required Python packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 2. Configuration

The project uses a `.env` file to manage sensitive information like API keys. An example file is provided.

1.  **Create your `.env` file:**
    Copy the example file to create your own local configuration file.
    ```bash
    cp .env.example .env
    ```

2.  **Edit your `.env` file:**
    Open the `.env` file in your editor and fill in the required values, such as your `OPENAI_API_KEY` and WordPress credentials. Detailed comments in the `.env.example` file explain each variable.

### 3. Usage

The main script for running the agent is `run.py`.

**To run the agent for a single keyword in dry-run mode:**

This is the safest way to start. It will generate the article but save it as a local HTML file in the `data/preview/` directory instead of publishing it.

```bash
python run.py --keyword "annual leave policies in China" --dry-run
```

**To process all keywords from the CSV file:**

The agent can read a list of keywords from `data/keywords.csv` and process them in a batch. Make sure the CSV file has a header row named `keyword`.

```bash
python run.py
```
*This will publish to WordPress by default if `WP_ENABLED` is `true` in your `.env` file.*

**Command-Line Arguments:**

-   `--keyword "your keyword"`: Processes only the specified keyword.
-   `--dry-run`: Generates the article but does not publish it to WordPress. Saves a local preview instead.
-   `--sleep <seconds>`: The number of seconds to wait between processing each keyword in batch mode. Defaults to `2.0`.

## Project Structure

-   `graph/`: Contains the LangGraph state machine logic (`state.py`, `nodes.py`, `build.py`).
-   `tools/`: Includes modules for specific tasks like keyword loading, content generation, and WordPress publishing.
-   `app/`: Contains the service adapters, providing a clean interface to external services.
-   `data/`: Holds data files.
    -   `keywords.csv`: The input list of keywords for the agent.
    -   `post_log.csv`: A log of all published articles, automatically maintained by the agent.
    -   `preview/`: Where HTML previews are saved during a dry run.
-   `templates/`: Contains prompt templates for the LLM.

## SDK

This project can also be used as an SDK. For more information on how to use the adapters as a standalone package, please see the `SDK_README.md` file.
