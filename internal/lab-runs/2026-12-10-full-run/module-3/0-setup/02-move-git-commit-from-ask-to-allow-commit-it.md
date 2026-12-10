# Move git commit from ask to allow, commit it

Step 102 of the run · shell command · exit 0

## Command

```bash
node -e "const fs=require('fs'),f='.claude/settings.json',s=JSON.parse(fs.readFileSync(f));s.permissions.ask=s.permissions.ask.filter(r=>r!=='Bash(git commit:*)');s.permissions.allow.push('Bash(git commit:*)');fs.writeFileSync(f,JSON.stringify(s,null,2)+'\n')" && node -e "JSON.parse(require('fs').readFileSync('.claude/settings.json'))" && git add .claude/settings.json && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'chore: let agents commit on their own' && git log --oneline -6
```

## Output

```text
bcc86c6 chore: let agents commit on their own
2ec5c2e chore: add skills for Module 3
34972ea chore: deny git reset --hard, block finishing with a failing check
2985e41 chore: probe the repo at session start
5a18f5d chore: add skills for Module 2
ce8dc22 docs: add workbooks
```
