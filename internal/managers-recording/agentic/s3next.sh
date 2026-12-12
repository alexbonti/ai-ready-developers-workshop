#!/bin/bash
# usage: s3next.sh N 'json'  -> answer judge S3-N, wait for S3-(N+1), print reply
cd /c/Users/Welcome/Documents/taskflow-agentic
n=$1; m=$((n+1))
(rec/ans.sh S3 $n "$2" 2 1 > S3-x.out 2>&1 &)
for i in $(seq 1 600); do sleep 3; grep -q "JUDGE S3-$m " rec-log.txt && break; grep -q "CLICK" <(tail -1 rec-log.txt) && [ -z "$NOTIFIED" ] && { echo "CLICK at $(date +%T)"; NOTIFIED=1; }; done
tail -2 rec-log.txt; sed -n '/## Claude/,/## git/p' judge/S3-$m.ask.md
