---
project: finances-os
status: active
github: github.com/samr1/finances-os
code-dir: C:\Users\samr1\projects\finances-os\
---

# finances-os — project brief

**What:** Android SMS → cashflow tracking → vault runway zone update
**Why:** Zero cashflow visibility → avoidance loop → runway surprises. This closes the loop.
**Deadline:** No hard deadline; MVP before runway hits 🟠

## Load at session start
1. Read [[KAIROS]] — full context
2. Filter [[task-tracker]] rows where Notes contains `proj:finances-os`
3. Check `Human/Wealth/runway.md` for current zone

## Current sprint
1. `sms-parser.py` — Android SMS Backup & Restore XML → transactions.csv
2. `cashflow.py` — transactions.csv → monthly burn by category
3. `runway-update.py` — computes zone → writes to vault runway.md (zone only)

## Input
- Android app: SMS Backup & Restore (free, Play Store / F-Droid)
- Export format: XML
- Transfer: USB or OneDrive → `C:\Users\samr1\projects\finances-os\data\`

## Privacy rules
- SMS data + ₹ figures: process locally via script / LM Studio only
- Never pass raw SMS content or transaction amounts to Claude API
- Vault writes: zone (🟢🟡🟠🔴) and % only — no raw ₹ (KAIROS Rule 2)

## Sprint 2 (after MVP)
- Stocks tracker (Yahoo Finance / NSE API)
- Passive income feed into runway gauge

## Links
- [[survival-project]] — primary track this serves (runway visibility)
- [[runway]] — target file for zone update output
- [[aios-master-reference]] — decisions already made (Part VI)
- [[task-tracker]] — filter `proj:finances-os` for current tasks
