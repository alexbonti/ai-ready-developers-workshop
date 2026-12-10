# Install and commit

Step 030 of the run · shell command · exit 0

## Command

```bash
git switch main && ls skills-library && mkdir -p .claude/skills
cp -r skills-library/mattpocock/grill-me skills-library/mattpocock/grilling .claude/skills/
cp -r skills-library/mattpocock/grill-with-docs skills-library/mattpocock/domain-modeling .claude/skills/
cp -r skills-library/mattpocock/prototype skills-library/mattpocock/tdd skills-library/mattpocock/pr .claude/skills/
cp -r skills-library/pstack/prove-it-works .claude/skills/
git add .claude/skills && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: add skills for Module 2' && ls .claude/skills | wc -l
```

## Output

```text
Your branch is up to date with 'origin/main'.
Already on 'main'
mattpocock
pstack
README.md
8
```
