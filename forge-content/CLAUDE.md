# FORGE Content Pipeline — Project Brief

## What this is

Automated content repurposing pipeline: one piece of writing → distributed across LinkedIn, email newsletter, blog, Pinterest, + carousel/story copy for manual Instagram posting.

## Goal

- Primary: SDE-2 job visibility via LinkedIn presence
- Secondary: audience building, portfolio signal, long-term direct income

## Source content

- Technical blog posts (engineering, system design, dev learnings)
- Vault learnings (SDE-2 prep notes, insights from watch-later content)

## Workflow

1. Write draft in `Library/content-pipeline/drafts/` using `_template.md`
2. Flip `publish: false` → `publish: true` in frontmatter
3. n8n picks it up within 30 min → Gemini reformats → distributes to all platforms
4. Carousel script + story copy land in `Machine/content-queue/ready/[title]/`
5. Post carousel/story manually (~2 min)

## Accounts needed (set up once)

- Typefully — LinkedIn scheduling (free tier)
- Beehiiv — email newsletter (free tier)  
- Dev.to OR Hashnode — blog platform (pick one)
- Pinterest Developer App — pin creation
- Gemini API key — already in FORGE routing

## Output per piece

| Output | Platform | Method |
|--------|----------|--------|
| LinkedIn post (200w) | LinkedIn | Typefully API → auto-scheduled |
| LinkedIn article (1500w) | LinkedIn | Typefully API → auto-scheduled |
| Email newsletter (500w) | Beehiiv | API → saved as draft |
| Blog post | Dev.to / Hashnode | API → published |
| Pinterest pin | Pinterest | API → created |
| Carousel script (10 slides) | Instagram | Vault file → manual post |
| Story copy (5 frames) | Instagram Stories | Vault file → manual post |

## n8n workflow

Import `Machine/n8n-workflows/content-pipeline.json` into n8n.
Configure credentials node with your API keys before activating.

## Tone / voice

Technical but accessible. SDE-focused audience (engineers, hiring managers, founders).
No fluff. Each piece ends with soft CTA: portfolio link or GitHub.

## Constraints

- No Reels automation (video = separate project)
- No Instagram carousel auto-post (Meta Business API approval required)
- No ₹/personal finance figures in published content
- Pattern-level only — no real names or private details
