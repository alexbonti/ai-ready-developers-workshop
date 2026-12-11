#!/bin/bash
# ans.sh ID N 'json' : answer judge ID-N, wait for ID-(N+1), print log and Claude's last reply
cd /c/Users/Welcome/Documents/taskflow-agentic
[ -n "$3" ] && printf '%s' "$3" > judge/$1-$2.json
n=$(( $2 + 1 ))
until [ -f judge/$1-$n.ask.md ] || grep -qE "ABORT|TIMEOUT|CLICK|rror|Exception|DONE" <(tail -2 rec-log.txt); do sleep 3; done
tail -${4:-5} rec-log.txt; sleep 1; [ -f judge/$1-$n.ask.md ] && sed -n '/last reply/,/^## git/p' judge/$1-$n.ask.md | head -${5:-80}
