# ADHD-OS — Executive Function Prosthetic

## Purpose
Multi-agent CLI (Google ADK) that routes natural-language input to specialist AI agents tuned for executive dysfunction: task initiation, time blindness, emotional regulation, momentum. Not another to-do list — a co-pilot.

## Repo
`Other_Worlds/adhd-os/` — cloned from `github.com/VJDiPaola/ADHD-OS`

## Stack
- **Google ADK** (LlmAgent) — agent framework
- **LiteLLM** — unified model routing (Gemini Flash + Claude Sonnet)
- **SQLite** — local persistence (adhd_os.db)
- **FastAPI + React** — optional dashboard
- **asyncio** — event-driven runtime

## Agent Roster
| Cluster | Agents | Model |
|---------|--------|-------|
| Orchestrator | Router, Session Summarizer | Gemini Flash |
| Activation | Task Initiator, Decomposer, Body Double | Claude (empathy) / Gemini (speed) |
| Temporal | Time Calibrator, Calendar Strategist, Focus Timer | Gemini Flash |
| Emotional | Catastrophe Check, RSD Shield, Motivation Engineer | Claude Sonnet |
| Reflection | Pattern Analyst, Reflector | Gemini Flash |

Deterministic state machines (no LLM): BodyDoubleMachine, FocusTimerMachine

## How to Run
```bash
python -m adhd_os.main
```
Requires `GOOGLE_API_KEY` and `ANTHROPIC_API_KEY`.

## Integration with FORGE
### Direct fits
- **Daily Rhythm Anchors** (§4): ADHD-OS replaces scattered morning capture + evening capture with `morning activation` / `shutdown` commands
- **Braindump routing**: ADHD-OS Decomposer breaks vague ideas into ≤10-min steps — use before `/braindump` writes to vault
- **Task-tracker**: Time Calibrator applies dynamic multiplier (energy + med window) — feed estimated durations into task-tracker
- **TickTick sync**: Pre-process task list through ADHD-OS Decomposer before pushing to TickTick

### Complementary to adhdLLM (Other_Worlds/adhdLLM/)
- **adhdLLM**: Local RAG over vault (query your own notes via Ollama)
- **ADHD-OS**: Executive function prosthetic (start tasks, manage time, regulate emotions)
- Together: ADHD-OS tells you *what to do*; adhdLLM helps you *retrieve what you know*

### API Routing (from KAIROS.md)
ADHD-OS already uses the correct model split per FORGE:
- Gemini Flash (cost-sensitive) → orchestrator, temporal, motivation, pattern analysis
- Claude Sonnet (quality) → task initiator, catastrophe check, RSD shield

## Key Commands (CLI)
| Input | What happens |
|-------|-------------|
| `stuck on [task]` | Task Initiator finds barrier → ≤5-min step |
| `decompose [task]` | Checkpointed plan with rabbit-hole warnings |
| `body double [task] for X min` | Deterministic check-in loop + desktop notifications |
| `time check [X min]` | Dynamic multiplier calibration |
| `[worry/anxiety]` | Catastrophe reality-testing |
| `make [task] fun` | Motivation strategies (speedruns, streaks, rewards) |
| `morning activation` | Energy/med/priorities → day structure |
| `shutdown` | Pattern analysis + session summary + save state |

## Constraints
- Google Gemini free tier: 5 RPM, 20 req/day (~4-6 full interactions)
- Claude key required for empathy agents
- Local SQLite only — no cloud sync
- Python 3.10+, Windows OK (use `set` for env vars)

## Tags
proj:adhd-os · build · AI-infra · executive-function · CLI · ADK
