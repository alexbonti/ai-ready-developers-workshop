# End of Module 1: undo (nothing in Module 1 is committed)

Step 027 of the run · shell command · exit 0

## Command

```bash
git restore . && git clean -fd >/dev/null && git status --short && git log --oneline | head -3
```

## Output

```text
ce8dc22 docs: add workbooks
82f50ed chore: initial commit
```
