# Step 2: the report

Step 026 of the run · shell command · exit 0

## Command

```bash
ls -la proof/ 2>&1; grep -oiE 'could not check|red|green|deliberate|curl' proof/report.html 2>/dev/null | sort | uniq -c
```

## Output

```text
total 50
drwxr-xr-x 1 Welcome 197121     0 Dec 10 17:37 .
drwxr-xr-x 1 Welcome 197121     0 Dec 10 17:37 ..
-rw-r--r-- 1 Welcome 197121   706 Dec 10 17:36 1-green.txt
-rw-r--r-- 1 Welcome 197121  3270 Dec 10 17:36 1-red.txt
-rw-r--r-- 1 Welcome 197121  2630 Dec 10 17:36 2-break.txt
-rw-r--r-- 1 Welcome 197121  1398 Dec 10 17:36 2-probe.txt
-rw-r--r-- 1 Welcome 197121  3650 Dec 10 17:36 3-real.txt
-rw-r--r-- 1 Welcome 197121  1098 Dec 10 17:37 4-check.txt
-rw-r--r-- 1 Welcome 197121 19989 Dec 10 17:37 report.html
-rw-r--r-- 1 Welcome 197121    93 Dec 10 17:36 server.log
      1 could not check
     19 curl
      1 deliberate
      1 Deliberate
      4 green
      1 Green
     13 red
      1 Red
```
