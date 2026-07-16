An Apache-style access log is available at `/app/access.log`. Parse it and write
a JSON report to `/app/report.json`.

The report must be a JSON object with exactly these three keys:

1. `total_requests` — integer: the total number of log entries
2. `unique_ips`     — integer: the number of distinct client IP addresses
3. `top_path`       — string: the URL path that appears most often in the log

Your submission is complete when `/app/report.json` exists and contains correct
values for all three fields.