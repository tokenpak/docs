---
title: Upgrade TokenPak
rung: 2
audience: Developers upgrading an existing TokenPak installation.
updated: 2026-12-15
status: current
---

# Upgrade TokenPak

Check the [latest PyPI package](https://pypi.org/project/tokenpak/) and its [release notes](https://github.com/tokenpak/tokenpak/releases/latest). This guide covers the public core through [1.34.0](https://github.com/tokenpak/tokenpak/releases/tag/v1.34.0). If your environment includes Pro, check the [package pairing](#pairing-with-pro) first.

## Check your installation

Run these in the shell and Python environment that start the proxy.

```bash
tokenpak --version
python -m pip show tokenpak
python -m pip show tokenpak-paid
```

A missing `tokenpak-paid` distribution is expected for a core-only environment. For a uv tool installation, inspect `uv tool list` and check its own environment. The current project's Python may be different.

Record the current package versions, extras, service command and configuration location. Keep a working copy of the environment for rollback. If a service manager starts your proxy, use it for the restart and avoid starting a second listener.

## Pairing with Pro

Pro is a separately distributed package. Check the exact pair supported by your Pro release before changing the core. Keep the current working pair if a compatible replacement is unavailable. A newer core on PyPI does not imply that Pro supports it.

Test both packages together in a new environment. Install the matching core first. Use only the designated private index for the Pro package. Run `python -m pip check` and confirm the compatibility check succeeds before switching the service. Keep active requests on the existing environment until they finish.

## Install and verify

For a core-only pip environment, use the same extras you installed originally. For example, to reproduce the documented core release in a fresh environment, run the following commands.

```bash
python -m pip install "tokenpak==1.34.0"
python -m pip check
tokenpak --version
tokenpak demo
```

For the newest public core in an existing core-only environment, use `python -m pip install --upgrade tokenpak` or `uv tool upgrade tokenpak`, depending on how you installed it.

After restarting your proxy through its usual launcher, compare the version in the local response with the package you installed.

```bash
curl http://127.0.0.1:8766/health
tokenpak status
```

If the versions differ, check which Python environment the service is using before changing configuration or running a second instance.

## What changed

| Release | What to verify |
| --- | --- |
| [1.34.0](https://github.com/tokenpak/tokenpak/releases/tag/v1.34.0) | Try `tokenpak demo` locally. On a running system, `tokenpak status --watch` shows the live terminal view. The dashboard includes cache, spending and handoff information. |
| [1.33.0](https://github.com/tokenpak/tokenpak/releases/tag/v1.33.0) | Use the [Python SDK](guides/python-sdk.md) to check local health, cache activity and recent handoffs. |
| [1.32.0](https://github.com/tokenpak/tokenpak/releases/tag/v1.32.0) | Review the migration notes and check your existing launcher and gateway settings. |
| [1.31.1](https://github.com/tokenpak/tokenpak/releases/tag/v1.31.1) | Recheck request size estimates for prompts that contain screenshots. |
| [1.31.0 and earlier](upgrading-1.31.0.md) | Check which local state directory the installation uses before migrating a home folder. |

## Installs with state in both home folders

If both `~/.tokenpak` and `~/.tpk` contain state, run `tokenpak home migrate` without `--apply` to inspect the plan. Read the [split home guidance](upgrading-1.31.0.md#installs-with-state-in-both-home-folders) and verify which files you need before applying any migration. A package upgrade alone does not combine histories.

## Roll back

If checks fail, leave the original service in place. If you switched it already, drain active requests, point the launcher back to the previous environment and verify its version and health. Restore the matching pair on Pro installations. Keep the original state folders intact. Reverting packages alone cannot undo a data migration.
