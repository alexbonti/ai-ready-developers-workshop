# Step 2: the report

Step 074 of the run · shell command · exit 0

## Command

```bash
ls -la proof/ 2>&1; grep -oiE 'could not check|red|green|deliberate|curl' proof/report.html 2>/dev/null | sort | uniq -c
```

## Output

```text
total 80
drwxr-xr-x 1 Welcome 197121     0 Dec 10 17:03 .
drwxr-xr-x 1 Welcome 197121     0 Dec 10 17:01 ..
-rw-r--r-- 1 Welcome 197121   664 Dec 10 17:01 01-green.txt
-rw-r--r-- 1 Welcome 197121 12794 Dec 10 17:01 01-red.txt
-rw-r--r-- 1 Welcome 197121  3416 Dec 10 17:01 02-break.txt
-rw-r--r-- 1 Welcome 197121   480 Dec 10 17:01 02-undo.txt
-rw-r--r-- 1 Welcome 197121  3943 Dec 10 17:02 03-real.txt
-rw-r--r-- 1 Welcome 197121    93 Dec 10 17:02 03-server.log
-rw-r--r-- 1 Welcome 197121   164 Dec 10 17:02 03-stop.txt
-rw-r--r-- 1 Welcome 197121  1078 Dec 10 17:02 04-check.txt
-rw-r--r-- 1 Welcome 197121  8305 Dec 10 17:03 build.mjs
-rw-r--r-- 1 Welcome 197121 26268 Dec 10 17:03 report.html
      1 could not check
     23 curl
      2 deliberate
      4 green
      9 red
      1 Red
```
