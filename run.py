# run.py
import argparse, os, time
from graph.build import build_graph
from graph.state import AgentState
from tools.keywords import load_keywords

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--keyword", type=str, default=None, help="Focus keyword to use")
    parser.add_argument("--dry-run", action="store_true", help="Generate only, do not publish")
    parser.add_argument("--sleep", type=float, default=2.0, help="Seconds to sleep between posts")
    args = parser.parse_args()

    os.environ["DRY_RUN"] = "1" if args.dry_run else "0"
    app = build_graph()

    def run_one(kw: str):
        state = AgentState(keyword=kw)
        app.invoke(state)
        print(f"[done] {kw}")

    if args.keyword:
        # ✅ 有传 keyword，就跑单条
        run_one(args.keyword)
    else:
        # ✅ 没传，就跑 data/keywords.csv 里的全部
        kws = load_keywords("data/keywords.csv")
        if not kws:
            raise SystemExit("No keywords found in data/keywords.csv")
        for i, kw in enumerate(kws, 1):
            print(f"\n[{i}/{len(kws)}] processing: {kw}")
            try:
                run_one(kw)
            except Exception as e:
                print(f"[error] {kw}: {e}")
            time.sleep(args.sleep)

if __name__ == "__main__":
    main()
