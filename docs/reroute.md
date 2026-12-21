---
title: "TokenPak Session Reroute"
rung: 2
audience: Developers configuring automatic continue-vs-cold-start session forecasting and TPK Handoff Paks.
updated: 2026-12-21
status: current
---

# TokenPak Session Reroute

**TokenPak Session Reroute** is TokenPak's automatic continue-vs-cold-start advisor
and pre-send circuit breaker. On every coding-agent turn, it calculates whether
continuing the current session (with a warm, expired, or cold prompt cache)
beats cold-starting a fresh session seeded with a compact **TPK Handoff Pak**.

---

## Why continuing a cached session is not always cheaper

A provider can charge less to read a cached prompt than to write a shorter
one. If you have one small edit left, keeping a warm session can cost less.
After the cache expires, the provider may charge to write the history again.

Compare the cumulative costs at the number of turns you expect to need.
The first row where starting fresh costs less depends on the model, cache
lifetime and handoff size. There may be no such row in the simulated period.
If the new session must reread files or repeat checks, allow for that extra
work before deciding to switch.

---

## Modes

| Mode | Behavior |
|------|----------|
| `advise` *(default)* | Evaluates every proxied request locally with zero upstream calls, attaches `X-TokenPak-Reroute*` response headers, and writes a TPK-1.x Handoff Pak when cold-starting wins. Never blocks traffic. |
| `enforce` | Pauses before provider send with HTTP `402` (`error.type = "tokenpak_reroute_recommended"`) carrying exact cost curves, break-even turns, and a ready-to-paste `seed_prompt`. Prepend `[TPK: reroute=skip]` or `[TPK: allow=once]` to continue the current session anyway. |
| `off` | Disabled (`TOKENPAK_REROUTE_ENABLED=0` or `reroute.mode: off`). |

---

## Configuration

Add a `reroute:` section to your TokenPak `config.yaml`:

```yaml
reroute:
  enabled: true
  mode: advise                 # off | advise | enforce
  horizon_turns: 6             # lookahead turns for break-even calculation
  min_history_tokens: 12000    # ignore short sessions below this history size
  min_savings_usd: 0.02        # minimum projected USD savings over horizon
  min_savings_pct: 15.0        # minimum % savings over horizon
  drift_threshold: 0.72        # topic-pivot score threshold (0.0–1.0)
  cache_ttl_seconds: 300       # ephemeral prompt-cache TTL window
  write_handoff_pak: true      # save TPK-1.x Handoff Paks under <home>/paks/handoffs/
```

Environment variable overrides:

- `TOKENPAK_REROUTE_ENABLED=1|0`
- `TOKENPAK_REROUTE_MODE=off|advise|enforce`
- `TOKENPAK_REROUTE_HORIZON_TURNS=6`
- `TOKENPAK_REROUTE_MIN_HISTORY_TOKENS=12000`
- `TOKENPAK_REROUTE_MIN_SAVINGS_USD=0.02`
- `TOKENPAK_REROUTE_MIN_SAVINGS_PCT=15.0`
- `TOKENPAK_REROUTE_DRIFT_THRESHOLD=0.72`
- `TOKENPAK_REROUTE_CACHE_TTL_SECONDS=300`
- `TOKENPAK_REROUTE_WRITE_HANDOFF=1|0`

---

## CLI reference

```bash
# Show active reroute config and scan recent monitor.db sessions
tokenpak reroute status --hours 24

# Compare the same conversation with a warm or expired cache, offline
tokenpak reroute simulate --model claude-fable-5-2 --history-tokens 80000 --cache warm
tokenpak reroute simulate --model claude-fable-5-2 --history-tokens 80000 --cache expired

# Model a change of topic
tokenpak reroute simulate --model claude-fable-5-2 --history-tokens 95000 --cache warm --drift 0.85

# Evaluate a live session or request JSON and display the TPK Handoff Pak
tokenpak reroute check --request-json request.json --pack

# Generate and save a validated TPK-1.x Handoff Pak (.pak.json)
tokenpak reroute pack --request-json request.json --out handoff.pak.json
```

---

## Local HTTP endpoint (`POST /v1/messages/reroute`)

Evaluate any `/v1/messages`-shaped request locally with zero upstream calls:

```bash
curl -s http://127.0.0.1:8766/v1/messages/reroute \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-fable-5-2",
    "messages": [{"role": "user", "content": "Switch gears to Kubernetes ingress TLS"}],
    "history_tokens": 85000,
    "system_tokens": 8000,
    "cache_state": "warm",
    "drift": 0.85
  }'
```

### Response headers

- `X-TokenPak-Reroute`: `continue` | `warn_reroute` | `reroute`
- `X-TokenPak-Reroute-Mode`: `advise` | `enforce`
- `X-TokenPak-Reroute-Cache`: `warm` | `expired` | `cold`
- `X-TokenPak-Reroute-Drift`: `on_topic` | `partial_shift` | `topic_pivot`
- `X-TokenPak-Reroute-Savings-USD`: projected net USD savings over the horizon
- `X-TokenPak-Reroute-Break-Even-Turns`: first turn where cold-starting beats continuing
- `X-TokenPak-Reroute-Handoff-Pak`: local path to the generated TPK Handoff Pak (when written)

### Inline bypass in `enforce` mode

When `reroute.mode: enforce` pauses a request with HTTP `402`, either start a
fresh session using the returned `seed_prompt`, or prepend
`[TPK: reroute=skip]` (or `[TPK: allow=once]`) to continue the current session.
TokenPak strips the `[TPK: ...]` prefix before forwarding upstream.
