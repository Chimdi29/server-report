# Server Report

A beginner friendly Python inventory report. It reads a JSON list of servers, prints status totals, identifies records without an owner tag, flags CPU usage at or above 80%, and exports flagged records to CSV.

## Requirements
- Python 3.10 or newer
- No third-party packages

## Run

```bash
python inventory.py
```

Input and output paths resolve beside the script, so the command works from any current directory. A successful run replaces `report.csv`. Missing or invalid JSON is reported without a traceback.

## Files and input
- `inventory.py` — reporting logic and command-line entry point.
- `servers.json` — sample input; the JSON root must be a list of server objects.
- `report.csv` — generated high CPU server list, with columns `name`, `env`, `status`, and `cpu`.

Each record may include `name`, `env`, `status`, `cpu`, and a `tags` object. The threshold is controlled by `CPU_THRESHOLD` in the script. Missing optional fields use safe defaults.

## Sample result

The supplied input has 7 servers (5 running, 2 stopped), with missing owner tags for `web-03` and `cache-01`. `web-01` and `cache-01` are at or above 80% CPU and appear in `report.csv`.
