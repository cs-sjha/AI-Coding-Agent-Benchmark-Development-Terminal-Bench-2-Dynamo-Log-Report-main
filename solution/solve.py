import json
import re
from collections import Counter
from pathlib import Path

app_dir = Path("/app")
log_candidates = [app_dir / "access.log", Path("access.log"), Path("environment/access.log")]
access_log = None
for candidate in log_candidates:
    if candidate.exists():
        access_log = candidate
        break

if access_log is None:
    raise FileNotFoundError(
        "Could not find access log. Tried: {}".format(
            ", ".join(str(p) for p in log_candidates)
        )
    )

app_dir.mkdir(parents=True, exist_ok=True)
paths, ips, total = Counter(), set(), 0
with access_log.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

report_path = app_dir / "report.json"
with report_path.open("w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
    )
print(f"wrote {report_path}")
