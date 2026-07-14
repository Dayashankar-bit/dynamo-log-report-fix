# Log Report

There is an access log at /app/access.log. Each non-empty line is one request
in the standard Apache format:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>
```

Read the log and write a summary report to /app/report.json.

## Success criteria

1. /app/report.json exists and contains a single valid JSON object.
2. The object has exactly three keys: total_requests, unique_ips and top_path.
3. total_requests is an integer giving the total number of requests in the log.
   Every non-empty line counts as one request.
4. unique_ips is an integer giving the number of distinct client IP addresses.
   The client IP is the first field on each line.
5. top_path is a string giving the path that was requested most often. The path
   is the second token inside the quoted request field (for example /index.html).
   There are no ties in this log.
