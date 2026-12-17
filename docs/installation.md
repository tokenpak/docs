---
title: Install TokenPak
rung: 1
audience: Developers installing the command line and Python SDK.
updated: 2026-12-15
status: current
---

# Install TokenPak

Choose the command line for Claude Code or Codex. Choose the Python package if you also want to import the SDK from a project. Both include a local demo.

If TokenPak is already installed, follow the [upgrade guide](upgrading.md) first. It covers existing service installations, state folders and paired Pro packages.

## Install the command line

If you have uv, use an isolated tool environment.

```bash
uv tool install tokenpak
tokenpak --version
tokenpak demo
```

The demo uses examples on your machine. It needs no provider account and sends no model request. Its numbers illustrate what the tools report. Your own session will have different results.

## Install the Python SDK

Use Python 3.10 or newer. Create a virtual environment inside the project directory.

```bash
python -m venv .venv
```

Activate it in your shell.

=== "macOS or Linux"

    ```bash
    source .venv/bin/activate
    ```

=== "Windows PowerShell"

    ```powershell
    .\.venv\Scripts\Activate.ps1
    ```

Install into that interpreter and check the environment.

```bash
python -m pip install tokenpak
python -m pip check
python -c "from tokenpak.sdk import TokenPakClient"
tokenpak --version
tokenpak demo
```

The import check exits quietly on success. A uv tool installation has a separate interpreter. To import the SDK, install it in the virtual environment used by your editor or script.

## Connect a local client

Start the proxy in a terminal and leave it running.

```bash
tokenpak serve --stats-footer
```

Open a second terminal. If you used a virtual environment, activate it there too. Check the local endpoint before you start a coding session.

```bash
curl http://127.0.0.1:8766/health
```

Look for `"status": "ok"`. Compare its version with `tokenpak --version` to check which installation is serving requests.

### Python client

The following script reads the local health endpoint. It uses no provider credentials and makes no model call.

```python
from tokenpak.sdk import TokenPakClient

with TokenPakClient("http://127.0.0.1:8766") as client:
    health = client.health()
    print(health["status"], health["version"])
```

See [Use TokenPak in a coding project](guides/python-sdk.md) to check the active session and inspect prompt cache reuse.

### Claude Code and Codex

Pick one launcher in your project directory. An authenticated client can use its existing login. Model requests use the provider account you choose and can incur charges.

```bash
tokenpak codex
```

Or start Claude Code.

```bash
tokenpak claude
```

In the proxy terminal, look for a receipt after a request. See the [quick start](QUICKSTART.md) for a complete walkthrough.

## Optional dependencies

Add only the extras your project needs.

| For | Installation command |
| --- | --- |
| Tokenizer support | `python -m pip install "tokenpak[tokens]"` |
| LiteLLM integration | `python -m pip install "tokenpak[integrations-litellm]"` |
| LlamaIndex integration | `python -m pip install "tokenpak[llamaindex]"` |
| AutoGen integration | `python -m pip install "tokenpak[autogen]"` |

Consult the [package metadata on PyPI](https://pypi.org/project/tokenpak/) for the complete list. The [adapter reference](adapters.md) describes the supported frameworks.

## Troubleshooting

- **Import fails.** Check `python -m pip show tokenpak` in the same interpreter your editor uses. Confirm the virtual environment is active.
- **Connection refused.** Check the proxy terminal for startup errors. The local URL and port must match the running service.
- **Port already in use.** Check the existing service first. For a second instance use `tokenpak serve --port 9000` and change the client URL to `http://127.0.0.1:9000`.
- **Provider access fails.** Verify the client login or your provider configuration before sending another request. A successful local health check tests the proxy only.

See [configuration](configuration.md), [error handling](error-handling.md) and [troubleshooting](troubleshooting.md).
