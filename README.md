# Dynamo Log Report

This repository contains a small Python solution for parsing an Apache-style access log and generating a JSON summary report.

## What it does

- Parses `environment/access.log`
- Counts total requests
- Counts unique client IP addresses
- Finds the most-requested path
- Writes results to `/app/report.json`

## Run locally

From the repository root:

```bash
python solution/solve.py
```

## Run in Docker

Build the image:

```bash
docker build -t log-report -f environment/Dockerfile .
```

Run the image with mounted folders:

```bash
docker run --rm -v "%CD%/environment:/app" -v "%CD%/solution:/solution" log-report python /solution/solve.py
```

After running, the report is available in `environment/report.json`.

## Testing

Install pytest and run:

```bash
python -m pytest tests/test_outputs.py -q
```

## Notes

- `environment/report.json` is generated output and should not be committed if it changes.
- The Dockerfile copies the log and support files from `environment/`.
