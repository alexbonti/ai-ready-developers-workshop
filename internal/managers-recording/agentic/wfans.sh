#!/bin/bash
# Answer the current round of an off-camera wayfinder session: rec/wfans.sh ID N 'text'
cd /c/Users/Welcome/Documents/taskflow-agentic
rec/ans.sh $1 $2 "{\"caption\":\"MARK a$2\",\"send\":\"$3\"}" 2 200 | tee wf-$1-a$2.md | sed -n '/## Claude/,$p'
