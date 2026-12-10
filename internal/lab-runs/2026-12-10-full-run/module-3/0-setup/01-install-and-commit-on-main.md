# Install and commit on main

Step 101 of the run · shell command · exit 0

## Command

```bash
git switch -q main && git status --short && mkdir -p .claude/skills
cp -r skills-library/mattpocock/wayfinder .claude/skills/
cp -r skills-library/mattpocock/grilling skills-library/mattpocock/domain-modeling .claude/skills/
cp -r skills-library/mattpocock/research skills-library/mattpocock/prototype .claude/skills/
cp -r skills-library/mattpocock/to-spec skills-library/mattpocock/to-tickets .claude/skills/
cp -r skills-library/mattpocock/implement skills-library/mattpocock/tdd .claude/skills/
cp -r skills-library/mattpocock/code-review skills-library/mattpocock/implement-spec .claude/skills/
cp -r skills-library/mattpocock/retro skills-library/mattpocock/writing-for-agents .claude/skills/
git add .claude/skills && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: add skills for Module 3' && ls .claude/skills | tr '\n' ' '
```

## Output

```text
code-review domain-modeling grilling grill-me grill-with-docs implement implement-spec pr prototype prove-it-works research retro tdd to-spec to-tickets wayfinder writing-for-agents
```
