#!/bin/bash
# ans.sh N 'json' : answer judge F56-N, wait for F56-(N+1), print log lines and Claude's last reply
cd /c/Users/Welcome/Documents/taskflow-foundations
[ -n "$2" ] && printf '%s' "$2" > judge/F56-$1.json
n=$(( $1 + 1 ))
until [ -f judge/F56-$n.ask.md ] || grep -qE "ABORT|TIMEOUT|CLICK|error|Exception" <(tail -3 rec-log.txt); do sleep 3; done
tail -6 rec-log.txt; sleep 1; sed -n '/last reply/,/^## git/p' judge/F56-$n.ask.md | head -${3:-40}
