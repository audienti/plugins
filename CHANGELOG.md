# Changelog

## 2026-12-09 — Engineering plugins moved to the private dev marketplace

- Removed `development-workflow` and `plan-loop-executor` from the Claude Code, Codex, and GrokBot catalogs. Both are Audienti engineering plugins and now ship from the private `audienti/dev-plugins` marketplace. This public catalog lists go-to-market plugins only.

## 2026-12-09 — Audienti methodology

- Added `audienti-methodology` 0.2.0 (`audienti/audienti-methodology`) to the Claude Code, Codex, and GrokBot catalogs. It plans campaigns as GTM experiments and learns from informant, champion and buyer conversations.

## 2026-12-07 — LinkedIn personal and company branding

- The marketplace now points to the original personal and company branding plugins. Each accepts a LinkedIn URL and an ICP and includes the V10 audit and rewrite workflow. These entries supersede the standalone profile audit.

## 2026-12-07 — LinkedIn profile audit

- Added `linkedin-profile-audit` for Claude Code, Codex, and GrokBot. Give the agent a profile URL and an ideal customer profile to get prioritized edits grounded in the visible profile.

## 2026-12-04 — Standard plugin cleanup and GrokBot marketplace support

- Added `.grok-plugin/marketplace.json` with pinned 40-character commit SHAs and `.grok-plugin/plugin.json` across all 16 standard plugins, plus `scripts/sync_grok_shas.py` and 3-way validation in `scripts/validate_marketplace.py`.
- Added `offer-research` (`audienti/offer-research`), replacing `sales-sheet-builder`.
- Updated `getting-started` (`audienti/getting-started` 0.2.0) for live Audienti (`app.audienti.com`) and split it into `getting-started` + `agent-capability-inventory`.
- Restored `linkedin-pain-finder` now that `audienti/linkedin-pain-finder` is public.
- Removed retired/superseded plugins: `sales-sheet-builder`, `prospect-planning`, `prospect-cadence`, and legacy `audienti`.

## 2026-11-05 — Remove exo

- Remove the `exo` plugin from the Codex catalog. Exo was the first attempt to replace V10 and is no longer used; Exora replaced it.

## 2026-10-29 — Enrichment and Boolean signal research

- Add contact enrichment 0.1.6 to both catalogs with confirmed-identity gating and honest provider-phone verification states.
- Update the signal research description for the reviewed 0.4.0 Boolean-question package.
- Preserve all previously published catalog entries.

## 2026-10-29 — Prospecting skill library

- Publish topic research, separate profile audience and outgoing-engagement research, planning, cadence and writing in both catalogs.
- Each listing points to an independent public plugin repository; no research records or execution credentials are distributed.


All notable changes to this repository will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Added `development-workflow` to the Codex and Claude Code catalogs: ten portable methodology skills with explicit repository setup.

- README: added an "Install" section with Claude Code and Codex steps, and a
  plain one-line description of each listed plugin. `exo` stays off the Claude
  Code list because its repo has no `.claude-plugin/plugin.json` yet.
- Added the `exo` plugin to the marketplace catalog.
- Added the `signal-prospect-research` plugin to the marketplace catalog.
- Added the `plan-loop-executor` plugin to the marketplace catalog.
- Added the `reddit-pain-finder` plugin to the marketplace catalog.
- Added the `linkedin-pain-finder` plugin to the marketplace catalog.
- Added the `twitter-signal-finder` plugin to the marketplace catalog.
- Added the `instagram-comment-finder` plugin to the marketplace catalog.
- Added the `facebook-comment-finder` plugin to the marketplace catalog.
- Added the `tiktok-comment-finder` plugin to the marketplace catalog.
- Added the `sales-sheet-builder` plugin to the Codex and Claude Code marketplace catalogs.
- Added proprietary copyright and attribution license notice.
- Added a Claude Code marketplace catalog at `.claude-plugin/marketplace.json` listing supported Audienti plugins.

### Removed

- Removed the unavailable `linkedin-pain-finder` listing from both catalogs and the current README after owner approval; its upstream returned GitHub 404.

### Changed

- Updated the `signal-prospect-research` marketplace source URL to `https://github.com/audienti/signal-research.git`.
- Corrected the repository architecture docs to reflect a catalog-only marketplace that points to external plugin repositories.
- Updated marketplace validation to enforce external `source.url` entries instead of local plugin-folder assumptions.
- Added an end-to-end maintainer guide for adding, updating, and removing marketplace plugins.
- Extended marketplace validation to cover the Claude Code catalog and cross-check it against the Codex catalog.
- Documented the dual-catalog (Codex and Claude Code) maintainer workflow.

## [0.1.0] - 2026-06-07

### Added

- Initialized the public `audienti` Codex marketplace repository.
- Added a valid empty marketplace catalog at `.agents/plugins/marketplace.json`.
- Added repository documentation and public-repo maintenance files.
- Added a marketplace validation script and GitHub Actions validation workflow.
