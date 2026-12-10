# Clone, install, skills, Lab 2.2 docs on the slice branch

Step 004 of the run · shell command · exit 0

## Command

```bash
git clone -q https://github.com/giatinhuynh/taskflow.git && cd taskflow && cp -r <home>/Documents/GitHub/ai-ready-developers-workshop/public/starter-repo/node_modules . && mkdir -p .claude/skills && cp -r skills-library/mattpocock/grill-me skills-library/mattpocock/grilling skills-library/mattpocock/grill-with-docs skills-library/mattpocock/domain-modeling skills-library/mattpocock/prototype skills-library/mattpocock/tdd skills-library/mattpocock/pr skills-library/pstack/prove-it-works .claude/skills/ && git add .claude/skills && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: add skills for Module 2' && git switch -q -c slice && git -c user.name=attendee -c user.email=attendee@example.invalid cherry-pick origin/solutions~4 >/dev/null && git log --oneline -4 && npm test 2>&1 | grep -E 'Tests '
```

## Output

```text
d9e413d docs: glossary and ADR for saved filters (Lab 2.2)
be26777 chore: add skills for Module 2
fdf8d76 docs: add workbooks
82f50ed chore: initial commit
[2m      Tests [22m [1m[32m24 passed[39m[22m[90m (24)[39m
```
