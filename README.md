# ai-blog-agent-graph (LangGraph版)

稳定的 Agent 状态机：**选词 → 生成 → 发布 → 记录**。

## 快速开始
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
vim .env  # 填写 OPENAI / WP
python run.py --keyword "annual leave policies in China" --dry-run
```
- `--dry-run` 会把 HTML 存到 `data/preview/*.html`，并记录关键词↔URL。
- 真发 WordPress：`.env` 里 `WP_ENABLED=true`（默认），并填好 WP 凭据。

## 结构
- `graph/`：LangGraph 状态机（state、nodes、build）
- `tools/`：关键词、内容生成、WP 发布、日志
- `data/keywords.csv`：关键词池
- `data/post_log.csv`：发布日志（程序自动写入）
