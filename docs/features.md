---
title: "Features"
created: 2026-03-24T19:05:55Z
updated: 2026-12-17
---
# Feature Matrix

All capabilities on this page ship in the Apache-2.0 open-source `tokenpak` package and run locally on `127.0.0.1`.

---

## Core Capabilities

| Category | Feature | Status | Notes |
|----------|---------|--------|-------|
| **Session Control** | Automatic Session Reroute (`tokenpak reroute`) | ✅ | Continue-vs-cold-start break-even forecasting, expired-cache TTL rewrite detection, topic-drift detection, TPK Handoff Paks, `advise` headers & `enforce` HTTP 402 mode |
| | Pre-Send TokenPakGuard | ✅ | Pre-send circuit breaker with context-window protection on by default, opt-in per-request & rolling session dollar caps, and inline `[TPK: allow=once max=$X]` release |
| **Cache & Forecasting** | Prompt-Cache Forensics (`tokenpak cache-audit`) | ✅ | Read-only `monitor.db` audit of hit rates, net provider cache savings vs. write overhead, median TTFB, and exact cache-invalidation root causes |
| | Calibrated Spend & Time Forecasting | ✅ | Empirical-Bayes p50/p90 output/cost/TTFB/duration bands (`/v1/messages/forecast`) + split-conformal session runway in Claude Code, Codex, and `tokenpak status` |
| **TokenPak Protocol (TPK)** | Knowledge Paks (`tokenpak pak`) | ✅ | Local-first TPK-1.x Paks (Handoff, Vault, Recall, Decision), JSON schemas, and conformance checks (`tokenpak doctor --conformance`) |
| | Lazy `ctx://` Context & Handoff Toolkit (`tokenpak context`) | ✅ | Content-addressed lazy `ctx://` chunks (`tokenpak context hook`), handoff codebooks, calibrated deferral routing, and multi-arm fidelity gates |
| **Core Proxy** | Multiple provider adapters | ✅ | Built-in adapters for Anthropic, OpenAI (Chat, Responses, Codex), Google Gemini, xAI Grok, plus passthrough |
| | Byte-preserved passthrough | ✅ | Default forwarding leaves conversation turns byte-identical so provider prompt caches stay warm |
| | Routing policy | ⚠️ | Configuration and observe-mode records; automatic model changes and fallback enforcement are opt-in |
| **Observability** | Local SQLite Request Log (`monitor.db`) | ✅ | Metadata-only request ledger (model, tokens, cache reads/writes, latency, causal cost attribution); prompt bodies are not stored by default |
| | Token usage & savings reports | ✅ | CLI (`tokenpak cost`, `tokenpak savings`, `tokenpak report`), CSV/JSON export, TUI & web dashboard |
| **Vault Integration** | Document indexing & semantic search | ✅ | Index local files (`.md`, `.txt`, `.pdf`, code AST/symbols) and search without an LLM call |
| | Context injection | ⚠️ | Off by default; opt-in via `TOKENPAK_VAULT_INJECTION` |
| **Optional Context Tools** | Explicit compaction & recipes | ✅ | Opt-in `tokenpak compress`, `tokenpak preview`, `tokenpak demo`, A/B replay, and 57 customizable YAML recipes |
| **Security & Errors** | Normalized errors & outbound DLP | ✅ | Consistent JSON error shapes across providers + local secret scanning (`warn` / `redact` / `block`) |

---

## Feature Details

### Local Proxy & Pre-Send Control

Point your coding agent or provider SDK at `http://127.0.0.1:8766` — no application code changes required:

```bash
# Start the local proxy with calibrated session runway footer
tokenpak serve --profile balanced --stats-footer
```

```python
import anthropic

client = anthropic.Anthropic(
    base_url="http://127.0.0.1:8766",
    api_key="sk-ant-...",
)
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello"}],
)
```

### Automatic Session Reroute & TPK Handoff Paks

TokenPak evaluates continue-vs-cold-start economics on every request (`advise` mode by default, or `enforce` mode with HTTP `402` and `[TPK: reroute=skip]`), and exposes both a CLI and a local HTTP endpoint (`POST /v1/messages/reroute`). See the [Session Reroute guide](reroute.md).

### Prompt-Cache Forensics & Calibrated Forecasting

Inspect cache health and per-request telemetry locally with zero provider calls:

```bash
tokenpak cache-audit --hours 24          # hit rates, net cache savings, invalidation causes
tokenpak reroute status --hours 24       # active config + saveable session reroutes
tokenpak status                          # proxy health, TokenPakGuard, session runway
tokenpak savings                         # causal savings ledger
```

### Optional Explicit Compaction

Explicit compaction tools (`tokenpak compress`, `tokenpak preview`, `tokenpak demo`) are opt-in and preserve role-bearing conversation turns on the default passthrough path so provider prompt caches stay intact.

---

## Configuration Example

```yaml
proxy:
  port: 8766
  host: 127.0.0.1

reroute:
  enabled: true
  mode: advise             # off | advise | enforce
  horizon_turns: 6
  drift_threshold: 0.72

tokenpak_guard:
  enabled: true
  default_context_window_percent: 90
  block_cost_usd: 0.0      # set > 0 to enforce per-request dollar cap
  session_block_cost_usd: 0.0
```

---

## Support & Licensing

**License:** Apache 2.0. The TokenPak name and logo are trademarks of TokenPak and are not licensed under Apache 2.0.

See [Home](index.md) for the full documentation map.
