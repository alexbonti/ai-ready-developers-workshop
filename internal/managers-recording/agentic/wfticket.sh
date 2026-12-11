#!/bin/bash
# One wayfinder ticket in a fresh off-camera session: open, answer yes, usage, quit.
ID=$1; cd /c/Users/Welcome/Documents/taskflow-agentic
powershell.exe -NoProfile -File rec/run.ps1 -Id $ID > /c/Users/Welcome/.claude/jobs/ee18ec19/tmp/$ID.out 2>&1 &
until [ -f judge/$ID-0.ask.md ]; do sleep 2; done
rec/ans.sh $ID 0 '{"caption":"MARK open","send":"/wayfinder .scratch/csv-import/map.md"}' 2 200 > wf-$ID-q.md
cat wf-$ID-q.md
