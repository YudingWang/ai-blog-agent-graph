from app.config import settings

def get_openai_client():
    """Return a configured OpenAI client (native SDK)."""
    try:
        from openai import OpenAI
    except Exception as e:
        raise RuntimeError("openai SDK is not installed. `pip install openai`") from e

    return OpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url or None
    )

def get_langchain_chat(model: str = "gpt-4o-mini", temperature: float = 0.2):
    """Return a LangChain ChatOpenAI wrapper (optional)."""
    try:
        from langchain_openai import ChatOpenAI
    except Exception as e:
        raise RuntimeError("langchain-openai not installed. `pip install langchain-openai`") from e

    return ChatOpenAI(
        model=model,
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url or None,
        temperature=temperature,
    )

def demo_completion(prompt: str) -> str:
    client = get_openai_client()
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content
