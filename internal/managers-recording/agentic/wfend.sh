#!/bin/bash
# End an off-camera session: /usage screenshot, quit, done. rec/wfend.sh ID N
cd /c/Users/Welcome/Documents/taskflow-agentic
rec/ans.sh $1 $2 '{"action":"usage"}' 3 1 >/dev/null; rec/ans.sh $1 $(($2+1)) '{"action":"quit"}' 2 1 >/dev/null; rec/ans.sh $1 $(($2+2)) '{"action":"done"}' 2 1 | grep DONE; ls videos/shots | grep "^$1-usage"
