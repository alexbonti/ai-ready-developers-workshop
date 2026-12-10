# Step 3-4: what the probe prints at session start

Step 036 of the run · shell command · exit 0

## Command

```bash
bash scripts/probe.sh 2>&1 | head -40
```

## Output

```text
== probe: taskflow on main ==

Changed files:
   M .claude/settings.json
  ?? notes.txt
  ?? scripts/probe.sh

Branches:
  main: on remote as origin/main (1 commit(s) not pushed)
  wip/probe-demo: NOT on any remote

Stashes:
  stash@{0}: On main: probe demo

Port 4310: in use

Could not check:
  - remote freshness: remote-tracking refs were not fetched, so branch status may be stale
```
