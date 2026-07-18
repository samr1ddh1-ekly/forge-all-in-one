# adhdLLM — API-First Agentic RAG for Personal Knowledge

## Purpose
Universal JSON API for querying personal Obsidian vault via local LLMs. No chat UI — structured queries return structured JSON.

## Stack
- **FastAPI** — REST endpoints (/health, /query, /agent/run, /memory/search, /memory/add)
- **LlamaIndex** — RAG pipeline (Obsidian → ChromaDB → retrieval)
- **LangGraph** — Tool-calling agent (retrieve_knowledge, search_memory, add_memory)
- **ChromaDB** — Local vector store (persistent at `data/chroma_db`)
- **Ollama** — Local inference (llama3.2 3B, all-minilm embedder)

## Key Endpoints
| Method | Path | Description |
|---|---|---|
| GET | /health | Service + index status |
| POST | /query | RAG query → {answer, sources[]} |
| POST | /agent/run | LangGraph agent → {response, tool_calls} |
| POST | /memory/add | Persist fact to JSONL |
| POST | /memory/search | Semantic memory lookup |

## Config
- `VAULT_PATH` → `C:/Users/samr1/OneDrive/Documents/Onedrive-codes/OneDrive/Obsidian Vault`
- `OLLAMA_BASE_URL` → `http://localhost:11434` (bundled from AnythingLLM)
- `OLLAMA_MODEL` → `llama3.2`
- `OLLAMA_EMBED_MODEL` → `all-minilm` (384-dim, 128-token context)
- `CHUNK_SIZE` → `128` (fits all-minilm context)
- `TOP_K` → `5`

## Current State
- ~1,280 / 5,231 chunks indexed (25%)
- All endpoints tested and passing
- Ollama running on bundled binary (AnythingLLM resources)
- Memory persistence via `data/memory.jsonl`

## Constraints
- RTX 4060 8GB VRAM → llama3.2 fits; 8B models need Q4_K_M quantization
- Python 3.13.2 in `.venv`
- ~3-4 hrs/day energy budget (KAIROS)
- 3 active projects (adhdLLM, ekly-ai, finances-os) — exceeds KAIROS Rule 7 limit

## Next
- Resume-capable seeder (track file hashes → incremental index)
- Full vault index (~5,231 chunks, ~20 min)
- Project CLAUDE.md for session persistence

## Tags
proj:adhdLLM · build · AI-infra · local-LLM · RAG