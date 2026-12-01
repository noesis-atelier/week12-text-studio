# ADR-0001: Adopt Tier-0 Shared Reusable CI, Public Pages PWA & AAIF Governance

- **Status:** Accepted
- **Date:** 2026-12-01
- **Standard:** MADR 4.0

## Context and Problem Statement

`noesis-atelier/week12-text-studio` publishes an interactive public Week 12 Reading Room, p5.js + ml5.js Text Studio, and offline `portable.html` via GitHub Pages (`pages.yml`) so portable devices can access the dark reading and creative-coding experience directly over HTTPS while `noesis-atelier/study-harness` stays `Tier-2 PRIVATE`.

## Decision Outcome

Adopt `noesis-atelier/.github` 40-char SHA-pinned reusable workflows (`_tier0-web-creative-gate.yml` and `_tier0-security-gate.yml`) via `.github/workflows/tier0-ci.yml` with top-level `permissions: {}`, ship offline-first PWA assets (`manifest.webmanifest`, `sw.js`, `portable.html`) via `pages.yml`, and publish original plain-English study companions paired with a direct link to the *Quanta Magazine* article.
