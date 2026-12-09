# Audienti Plugin Marketplace

Public plugin marketplace catalog for **Claude Code**, **Codex**, and **GrokBot / Grok Build**.

This repository is catalog-only:
- `.agents/plugins/marketplace.json` — Codex catalog
- `.claude-plugin/marketplace.json` — Claude Code catalog
- `.grok-plugin/marketplace.json` — GrokBot / Grok Build catalog (with pinned 40-character commit SHAs)
- Each entry points to its own public upstream repository under `github.com/audienti`.

## Install

### Claude Code

```bash
claude plugin marketplace add audienti/plugins
claude plugin install getting-started@audienti
```

*(If Claude Code prompts about SSH access rights, run with `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.)*

### Codex

```bash
codex plugin marketplace add audienti/plugins
codex plugin add getting-started@audienti
```

### GrokBot / Grok Build

Add `https://github.com/audienti/plugins` as a plugin marketplace (`.grok-plugin/marketplace.json`), or ask your GrokBot directly in chat:

> *"Install the Audienti plugin `getting-started` from `https://github.com/audienti/getting-started` (or browse `https://github.com/audienti/plugins`)."*

Connected Audienti agents (`https://app.audienti.com/llms.txt`) can also pull core governed skill briefs directly via `audienti skills list --json` and `audienti skills show <id> --json`.

## Published plugins (19)

All 19 plugins are public and listed identically across Claude Code, Codex, and GrokBot.

### Core Audienti GTM

| Plugin | What it does | Source |
|---|---|---|
| `getting-started` | Onboarding + standalone `agent-capability-inventory` skill for connected Audienti agents. | [audienti/getting-started](https://github.com/audienti/getting-started) |
| `offer-research` | Researches and validates a B2B offer into 7 visibility-scoped artifacts (positioning spine, live validation, competitors, signal blueprint, sales sheet, workbook, campaign draft). | [audienti/offer-research](https://github.com/audienti/offer-research) |
| `audienti-methodology` | Plans Audienti campaigns as disciplined GTM experiments and learns from informant, champion and buyer conversations. | [audienti/audienti-methodology](https://github.com/audienti/audienti-methodology) |
| `linkedin-personal-branding` | Review a member profile against an ICP, analyze activity, and rewrite the headline, About and Featured. The full personal kit adds eight assets and 60 posts. | [audienti/linkedin-personal-branding](https://github.com/audienti/linkedin-personal-branding) |
| `linkedin-company-branding` | Review a company page against an ICP, analyze its feed and employee amplification, and rewrite the page. The full company kit adds four flagships and a 60-day plan. | [audienti/linkedin-company-branding](https://github.com/audienti/linkedin-company-branding) |
| `signal-prospect-research` | Researches scoped Boolean company/person signals, company fit, and relevant people with sourced evidence. | [audienti/signal-research](https://github.com/audienti/signal-research) |
| `topic-prospect-research` | Finds public topic conversations and verifies participating prospects against the offer, ICP, and premise. | [audienti/topic-research](https://github.com/audienti/topic-research) |
| `profile-audience-targeting` | Finds and qualifies people commenting on or reacting to seed-profile content. | [audienti/profile-audience-targeting](https://github.com/audienti/profile-audience-targeting) |
| `profile-engagement-targeting` | Finds and qualifies counterparties of a seed profile's outgoing engagements. | [audienti/profile-engagement-targeting](https://github.com/audienti/profile-engagement-targeting) |
| `prospect-contact-enrichment` | Researches direct business contact channels with identity and verification evidence. | [audienti/prospect-contact-enrichment](https://github.com/audienti/prospect-contact-enrichment) |
| `prospect-writing` | Prepares evidence-grounded outreach drafts for Operator review, without sending. | [audienti/prospect-writing](https://github.com/audienti/prospect-writing) |

### Social Signal Finders

| Plugin | What it does | Source |
|---|---|---|
| `linkedin-pain-finder` | Finds real LinkedIn posts worth engaging now for buyer signal or audience visibility. | [audienti/linkedin-pain-finder](https://github.com/audienti/linkedin-pain-finder) |
| `reddit-pain-finder` | Finds real Reddit threads worth engaging now for buyer signal or audience visibility. | [audienti/reddit-pain-finder](https://github.com/audienti/reddit-pain-finder) |
| `twitter-signal-finder` | Finds real Twitter/X posts worth engaging now for buyer signal or audience visibility. | [audienti/twitter-signal-finder](https://github.com/audienti/twitter-signal-finder) |
| `instagram-comment-finder` | Finds real Instagram posts and comments worth engaging now for buyer signal or audience visibility. | [audienti/instagram-comment-finder](https://github.com/audienti/instagram-comment-finder) |
| `facebook-comment-finder` | Finds real Facebook posts and comments worth engaging now for buyer signal or audience visibility. | [audienti/facebook-comment-finder](https://github.com/audienti/facebook-comment-finder) |
| `tiktok-comment-finder` | Finds real TikTok videos and comments worth engaging now for buyer signal or audience visibility. | [audienti/tiktok-comment-finder](https://github.com/audienti/tiktok-comment-finder) |

### Engineering

| Plugin | What it does | Source |
|---|---|---|
| `plan-loop-executor` | Executes written implementation plans through a controller-owned, test-first task loop. | [audienti/plan-loop-executor](https://github.com/audienti/plan-loop-executor) |
| `development-workflow` | Portable development methodology across languages and environments. | [audienti/development-workflow](https://github.com/audienti/development-workflow) |

## Maintainer workflow

1. Update or publish the upstream public plugin repo with `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, and `.grok-plugin/plugin.json`.
2. Update all three marketplace manifests (run `python3 scripts/sync_grok_shas.py` to refresh pinned Grok SHAs).
3. Run `python3 scripts/validate_marketplace.py`.
4. Update `CHANGELOG.md` and `README.md` in the same PR.

## License

Copyright (c) 2026 OMALab, Inc. All rights reserved.
