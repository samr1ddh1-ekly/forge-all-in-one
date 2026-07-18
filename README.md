# FORGE — All-in-One

Personal AI life OS projects. Multi-agent systems, finance tracking, and knowledge tools.

> Open in GitHub Codespaces to run from any device (mobile browser included).

## Projects

| Project | Status | What it does |
|---------|--------|-------------|
| [`adhd-os/`](adhd-os/) | Active | Multi-agent CLI for executive dysfunction — task initiation, time blindness, emotional regulation |
| [`finances-os/`](finances-os/) | MVP | Android SMS → cashflow tracking → vault runway zone |
| [`adhdLLM/`](adhdLLM/) | Brief | Local RAG over vault notes via Ollama |
| [`ekly-ai/`](ekly-ai/) | Brief | AI project — TBD |
| [`forge-content/`](forge-content/) | Brief | Content pipeline for vault |
| [`indy-forge/`](indy-forge/) | Brief | Independent forge — TBD |

## Quick Start (Codespaces)

1. Click **Code** → **Codespaces** → **Create codespace on main**
2. Wait for setup (~2 min)
3. Run:
   ```bash
   # ADHD-OS
   cd adhd-os
   export GOOGLE_API_KEY="your-key"
   export ANTHROPIC_API_KEY="your-key"
   python -m adhd_os.main

   # Dashboard (optional)
   uvicorn adhd_os.dashboard.backend:app --reload --port 8000
   ```

## Quick Start (Local)

```bash
git clone https://github.com/samr1ddh1-ekly/forge-all-in-one.git
cd forge-all-in-one
pip install -r adhd-os/requirements.txt
```

## Environment Variables

| Variable | Used by | Where to get |
|----------|---------|-------------|
| `GOOGLE_API_KEY` | adhd-os | [Google AI Studio](https://aistudio.google.com/apikey) |
| `ANTHROPIC_API_KEY` | adhd-os | [Anthropic Console](https://console.anthropic.com/) |

Never commit API keys. Use `.env` files locally or Codespaces secrets.

## Structure

```
forge-all-in-one/
├── adhd-os/          # Multi-agent CLI (Google ADK + LiteLLM)
├── adhdLLM/          # Local RAG (Ollama)
├── ekly-ai/          # AI project
├── finances-os/      # SMS → cashflow
├── forge-content/    # Content pipeline
├── indy-forge/       # Independent forge
└── .devcontainer/    # GitHub Codespaces config
```

## License

MIT (each project may have its own license — check subdirectories)
