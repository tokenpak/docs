---
title: Use the Python SDK in a coding project
rung: 2
audience: Developers and tool authors who want to query a local TokenPak proxy.
updated: 2026-12-15
status: current
---

# Use the Python SDK in a coding project

Use the same local proxy for a coding agent and a Python script. The script below checks the connection, reads the last day of prompt cache activity and lists recent handoffs. It makes no model request.

## Start with a local example

Install the [Python package](../installation.md#install-the-python-sdk) in the environment your project uses. The control plane client is available in TokenPak 1.33.0 and later.

```bash
python -m pip show tokenpak
tokenpak demo
```

The demo uses sample data. To read your own local records, start the proxy in a separate terminal if it is not already running.

```bash
tokenpak serve --stats-footer
```

## Inspect your session

Save this as `check_context.py` and run `python check_context.py` from your project.

```python
from tokenpak.sdk import TokenPakClient

with TokenPakClient("http://127.0.0.1:8766", timeout_s=5) as client:
    health = client.health()
    print("Proxy", health["status"], health["version"])
    if health["status"] != "ok":
        raise SystemExit("Check the proxy before inspecting a session.")

    audit = client.cache_audit(hours=24)
    handoffs = client.list_handoffs(limit=3)
    summary = audit.get("summary", {})
    print("Requests in 24 hours", summary.get("requests", "unavailable"))
    print("Cache hits", summary.get("cache_hit_requests", "unavailable"))
    print("Handoff report fields", sorted(handoffs))
```

The context manager closes the client. This example prints counts and field names so that prompt contents and handoff text stay out of your terminal output. A new installation can have an empty history. Connect [Claude Code](claude-code.md) or [Codex](codex.md) to the same proxy if you want to collect real activity. Provider usage can incur charges.

## Pick a next step

| What you want to know | Where to look | How to read it |
| --- | --- | --- |
| Is my editor using the right proxy? | `client.health()` and the receipt in your proxy terminal | Compare the running version and port with the installation you selected. A health check alone cannot prove that the editor uses that route. |
| Did a prompt change affect reuse? | `client.cache_audit(hours=24)` or `tokenpak cache-audit --hours 24` | Compare similar requests on the same model. Separate provider cache reads and writes from explicit text reduction. |
| Should I start a new thread? | `client.session_economics(session_id=...)` and `client.list_handoffs(limit=3)` | Inspect the active session and the proposed handoff. Check that it keeps the failing test, constraints and any work still in progress. |

For example, before moving a debugging task to a new thread, record the failing assertion and the relevant file names. After the handoff, run the same test. A smaller prompt helps only if the next thread still has the evidence needed to fix the bug.

Keep reports local until you have reviewed their contents. See [session reroute](../reroute.md) for the available modes and [measurement methodology](../measurement-methodology.md) for interpreting estimates.
