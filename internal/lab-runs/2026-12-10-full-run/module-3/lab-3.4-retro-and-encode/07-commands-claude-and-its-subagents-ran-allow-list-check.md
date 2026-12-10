# Commands Claude and its subagents ran (allow-list check)

Step 141 of the run · shell command · exit 0

## Command

```bash
cut -d' ' -f2- <scratch> | awk '{print $1, $2}' | sort | uniq -c | sort -rn | head -30
```

## Output

```text
     89 cd "<taskflow>"
     11 cd <taskflow>
      4 git -C
      3 git log
      3 cd "<home>/Documents/GitHub/founder-handbook"
      2 sed -n
      2 powershell -NoProfile
      2 npm run
      2 export NO_COLOR=1;
      2 { echo
      1 wmic process
      1 wc -l
      1 PORT=4311 npm
      1 npx vitest
      1 node proof/build.mjs
      1 node -e
      1 mkdir -p
      1 ls; ls
      1 ls -R
      1 ls -a;
      1 ls .claude
      1 grep -n
      1 grep -E
      1 git worktree
      1 git reset
      1 git diff
      1 for i
      1 cd "<taskflow>/.claude/worktrees/agent-aac2dccfd7c0a9527"
      1 cd "<taskflow>";
      1 cd "<scratch>"
```
