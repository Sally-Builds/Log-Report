There's an Apache-style access log at /app/access.log. Parse it and write a JSON summary report to /app/out.json.

The report must be a single JSON object with exactly these three keys:

1. total_requests — an integer giving the total number of log lines (requests) in /app/access.log.
2. unique_ips — an integer giving the count of distinct client IP addresses that appear in the log.
3. top_path — a string giving the single request path (e.g. /index.html) that appears most often in the log. If there's a tie, any of the tied paths is acceptable.

Write the output to /app/out.json as valid, parseable JSON, e.g.:

{"total_requests": 1234, "unique_ips": 56, "top_path": "/index.html"}
