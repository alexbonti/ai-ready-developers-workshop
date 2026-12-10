# Step 4: only prototype/ new? delete it

Step 053 of the run · shell command · exit 0

## Command

```bash
git status --short --untracked-files=all; rm -rf prototype; git status --short; echo '(empty = clean)'
```

## Output

```text
?? prototype/saved-filter-precedence.prototype.html
(empty = clean)
```
