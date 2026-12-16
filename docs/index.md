---
title: TokenPak
rung: 1
audience: Developers evaluating or getting started with TokenPak.
updated: 2026-12-15
status: current
hide:
  - navigation
  - toc
---

# TokenPak

## Try a failing test

An empty cart returns `None` instead of zero. The useful evidence is a small function, a test and the failure. Forty copies of the same setup message make that evidence harder to find.

[Compare the two logs and see the prompt](QUICKSTART.md#compare-two-test-runs). You can read the example without installing anything or connecting a provider.

For an offline tour of session costs, handoffs and spending limits, use Python 3.10 or later.

```bash
python -m pip install tokenpak
tokenpak demo
```

## Connect your coding agent

**The local TIP control plane for coding agents.**

TokenPak sits locally on `127.0.0.1` between Claude Code, Codex, or your LLM SDK
and your upstream provider. Default passthrough preserves conversation turns
byte-for-byte so provider prompt caches stay warm, while giving you real-time
visibility and pre-send economic control over every request.

**Know how far your agent can go — and exactly when to start fresh.**

- **Automatic Session Reroute (`tokenpak reroute`):** Evaluates continue-vs-cold-start
  break-even economics on every turn across warm prompt caches, expired 5-minute
  TTL `1.25×` rewrite penalties, and off-topic topic pivots. Generates a compact
  **TIP-1.x Handoff Pak** automatically (`advise` response headers by default, or
  `enforce` HTTP `402` circuit breaker with `[TIP: reroute=skip]`). See
  [Session Reroute](reroute.md).
- **Pre-Send Spend Guard:** Stops runaway token spikes and rolling session drain
  before provider send with structured HTTP `402` responses and inline
  `[TIP: allow=once max=$X]` release.
- **Prompt-Cache Forensics (`tokenpak cache-audit`):** Reads your local SQLite
  flight recorder (`monitor.db`) to report true prompt-cache hit rates, net
  provider cache savings vs. write overhead, median TTFB, and exact cache-invalidation
  root causes (`tools_changed`, `mcp_server_added`, `system_changed`,
  `cache_control_position_changed`).
- **Calibrated Spend & Time Forecasting (`/v1/messages/forecast`):** Empirical-Bayes
  p50/p90 output token, cost, TTFB, and duration bands blended from your own
  session and model history, plus split-conformal session runway in the Claude
  Code footer, Codex pane, and `tokenpak status`. Models without enough local
  history honestly show `learning`.
- **TIP Spine — Portable Knowledge Paks & Lazy `ctx://` Context:** Structured,
  local-first TIP-1.x Paks (Handoff Paks, Vault Paks), lazy content-addressed
  `ctx://` chunks (`tokenpak ica hook`), semantic vault indexing, and optional
  cache-safe compaction tools when you explicitly opt in.

Provider-bound requests travel directly to your configured provider; TokenPak
operates no cloud relay and requires no application code changes.

---

## Core capabilities

- **TIP Session Reroute (`tokenpak reroute`, `POST /v1/messages/reroute`)** —
  continue-vs-cold-start cost curve simulation, expired-cache TTL rewrite detection,
  topic-pivot detection, and automatic TIP Handoff Pak generation. See
  [Session Reroute](reroute.md).
- **Pre-Send Spend Guard** — context-window protection on by default, plus opt-in
  per-request and rolling session dollar caps that pause before upstream send.
- **Prompt-Cache Forensics (`tokenpak cache-audit`)** — inspect hit rates, net
  provider cache savings, median cache-read share, median TTFB, and top
  cache-invalidation causes from `monitor.db`.
- **Session Trip Computer & Calibrated Forecasting** — measured usage, empirical
  per-request cost/time bands, and walk-forward split-conformal session runway in
  Claude Code, Codex, and `tokenpak status`. See
  [terminal forecasts](companion-session-forecast.md).
- **Local Flight Recorder & Causal Attribution** — every request recorded locally
  in SQLite with causal attribution that keeps provider cache reuse separate from
  optional explicit compaction. See [Savings](SAVINGS.md) and
  [measurement methodology](measurement-methodology.md).
- **TIP-1.0 Protocol Contracts & Portable Paks** — canonical headers, metadata
  fields, capability labels, manifest schemas, Handoff Paks, Vault Paks, and
  conformance checks via `tokenpak doctor --conformance`.
- **First-Class & SDK Client Support** — first-class Claude Code and Codex
  integrations; tested Anthropic SDK, OpenAI SDK, and LiteLLM adapters;
  compatibility targets for Cursor, Cline, Continue, and Aider.
- **Vault Indexing & Semantic Search** — index your codebase locally and search
  without an LLM call.
- **Optional Cache-Safe Context Tools** — explicit compaction commands
  (`tokenpak compress`, `tokenpak preview`, `tokenpak demo`), customizable YAML
  recipes, and A/B replay.

---

## Quick start

[Check the local proxy from Python](guides/python-sdk.md) or run your usual coding agent in a second terminal. Provider requests can incur charges.

```bash
tokenpak serve --profile balanced --stats-footer # terminal 1
tokenpak codex                                   # terminal 2 (or: tokenpak claude)
```

Then inspect your cache health and session reroute economics:

```bash
tokenpak cache-audit --hours 24
tokenpak reroute status --hours 24
tokenpak reroute simulate --history-tokens 80000 --cache expired
```

→ [5-minute Quick Start](QUICKSTART.md)
→ [Session Reroute Guide](reroute.md)

---

## Documentation map

| Section | What it covers |
|---------|-----------------|
| [Quick Start](QUICKSTART.md)               | Install, start the local proxy, connect Claude Code/Codex/SDKs, verify receipts |
| [Session Reroute](reroute.md)              | Continue-vs-cold-start forecasting, topic-drift detection, and TIP Handoff Paks |
| [Terminal Forecasts](companion-session-forecast.md) | Calibrated session runway in Claude Code and Codex |
| [Configuration](configuration.md)          | YAML + environment variables (`reroute:`, `spend_guard:`, proxy settings) |
| [Environment Variables](env-vars.md)       | Complete `TOKENPAK_*` reference |
| [Python SDK](guides/python-sdk.md) | Read local health, cache activity and handoffs |
| [CLI Reference](cli-reference.md)          | Verbs, flags, and exit codes |
| [Architecture](architecture.md)            | Three planes, TIP spine, and proxy-centered design |
| [Savings](SAVINGS.md)                      | Causal attribution of provider cache hits vs. explicit compaction |
| [Security](SECURITY.md)                    | Auth tokens, TLS, DLP scanning, audit logging, data privacy |
| [Troubleshooting](troubleshooting.md)      | Common symptoms and fixes |
| [Known Limitations](KNOWN_LIMITATIONS.md)  | Current scope boundaries and workarounds |
| [Recall Overview](recall/index.md)         | Portable Paks, reason codes, and risk flags |
| [Client Guides](guides/claude-code.md)     | Per-client walkthroughs (Claude Code, Codex CLI, Gemini CLI, Anthropic/OpenAI SDK) |

---

## Source and package

- **GitHub**: [github.com/tokenpak/tokenpak](https://github.com/tokenpak/tokenpak)
- **PyPI**: [pypi.org/project/tokenpak](https://pypi.org/project/tokenpak/)
