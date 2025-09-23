"""Quick sanity check for the SDK adapter layer.

Usage:
    export OPENAI_API_KEY=sk-...
    python -m examples.demo_sdk
"""
from app.adapters.monitoring import init_monitoring
from app.adapters.llm import demo_completion
from app.adapters.analytics import analytics

def main():
    init_monitoring()
    print("[demo] monitoring initialized (if DSN present).")

    out = demo_completion("Say hello in 5 words.")
    print("[demo] openai completion:", out)

    analytics.capture("demo_user", "demo_run", {"ok": True})
    print("[demo] analytics sent (if enabled).")

if __name__ == "__main__":
    main()
