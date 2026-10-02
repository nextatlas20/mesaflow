# mesaflow

`mesaflow` is a lightweight toolkit for building event-processing pipelines in
Python. It provides a small scheduler, tumbling-window aggregation helpers,
pluggable state stores, and an HTTP ingestion server.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .
mesaflow --config pipeline.yaml
```

Pipelines are described by a small YAML file that names the source and sink
adapters. The runtime is intentionally dependency-light so it can be embedded
in existing services.

## Repository layout

- `src/mesaflow/scheduler.py` — cron-style scheduling primitives
- `src/mesaflow/windows.py` — window assignment helpers
- `src/mesaflow/store.py` — manifest-backed state store
- `src/mesaflow/api.py` — HTTP ingestion handler
- `src/mesaflow/cli.py` — command-line entry points

## Development

Run the test suite with `pytest`. The release branch is cut from `main` and is
staged for the next minor release.
