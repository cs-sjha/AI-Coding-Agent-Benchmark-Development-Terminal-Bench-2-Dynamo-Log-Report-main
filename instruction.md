The repository includes an Apache-style access log at `environment/access.log`.
Your task is to parse that log and create a JSON summary report at `/app/report.json`.
The report should include:
- `total_requests`: total requests processed
- `unique_ips`: number of unique client IPs
- `top_path`: the most requested path

The solution should run inside Docker using the provided `environment/Dockerfile` and produce `/app/report.json` when executed.
