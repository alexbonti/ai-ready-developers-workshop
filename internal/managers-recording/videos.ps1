param([string]$Video)
. "$PSScriptRoot\fnd.ps1"
$script:workSecs = 0
function Fixes([string]$id) {
  $n = 0
  while ($true) {
    $j = Judge "$id-$n" 'Next correction (caption + send), or done (caption optional).'
    if ($j.caption -and -not $j.send) { Caption $j.caption; Hold ([int]($(if ($j.hold) { $j.hold } else { 8 }))) }
    if ($j.done) { break }
    $n++; Say $j.caption $j.send; Hold 6
  }
  Log "  corrections typed: $n"
}
$SPEC = @'
GOAL:    Let users see their tasks in a useful order.
WHERE:   GET /tasks in src/routes/tasks.ts
RULES:   Add sort=dueDate or sort=title, ascending.
         Tasks with no due date go last.
         Any other sort value returns 400.
         No new packages. Don't touch README.md.
EXAMPLE: ?sort=dueDate lists the earliest due task first
VERIFICATION:
         npm run check passes, with a test per rule.
'@
$SKILL = @'
Create a skill in .claude/skills/spec-first/SKILL.md with this front matter:
name: spec-first
description: Use when asked to add or change a feature. Turns a short request into a spec and asks before building.
And these steps:
1. Read the code the request touches. Look facts up yourself.
2. Write a spec with five parts: GOAL, WHERE, RULES, EXAMPLE, VERIFICATION.
3. Under RULES, list every choice the request left open, with your recommendation.
4. Show me the spec and ask: "Build it?" Do not edit any file until I say go.
'@
$CLEAN = @'
Clean up AGENTS.md. Keep only what you couldn't work out by reading this repo:
- commands that actually run (check package.json)
- traps specific to this repo, each with the file where it happens
- conventions that differ from the usual default
Cut generic advice, status notes and TODOs, and anything the code already shows
(folder layout, tech stack).
Show me the diff before you save.
'@
switch ($Video) {
  'F1' {
    Prep 'demo/foundations'; Rec 'F1-lazy-sorting'
    Caption 'F1 · A one-line request, no spec'; Hold 3
    Launch 'A fresh Claude Code session. Bottom line: context used and cost so far.'
    Say 'We ask the way most of us start: one line.' 'Add sorting to the tasks endpoint.'
    Caption 'Claude built it straight away. It asked us nothing.'; Hold 8
    Fixes 'F1'
    ContextStep 'How much of Claude''s working memory the session used'
    UsageStep 'What it cost: time, tokens and money'
    RecStop
  }
  'F2' {
    Prep 'demo/foundations'; Rec 'F2-spec-sorting'
    Caption 'F2 · The same request, as a five-part spec'; Hold 3
    Launch 'A fresh session: same repo, same model'
    Say 'Goal, where, rules, example, verification: every choice decided before it starts.' $SPEC
    Caption 'One go. Does it match what we asked for?'; Hold 8
    Fixes 'F2'
    ContextStep 'How much of Claude''s working memory the session used'
    UsageStep 'What it cost: time, tokens and money'
    RecStop
  }
  'F3' {
    Prep 'demo/foundations'; Rec 'F3-rushed-pagination'
    Caption 'F3 · A rushed one-liner, no skill'; Hold 3
    Launch 'A fresh session'
    Say 'In a hurry, we type one line.' 'Add pagination to GET /tasks.'
    Caption 'Built and done. No questions asked.'; Hold 8
    Say 'We ask what it decided on our behalf.' 'List the decisions you made that I didn''t ask for. One short line each.'
    Hold 10
    Fixes 'F3'
    ContextStep 'How much of Claude''s working memory the session used'
    UsageStep 'What it cost: time, tokens and money'
    RecStop
  }
  'F4' {
    Prep 'demo/foundations'; Rec 'F4-spec-first-skill'
    Caption 'F4 · Save the spec habit as a skill'; Hold 3
    Launch 'A fresh session'
    Say 'We ask Claude to write the skill: a name, when to use it, and four steps.' $SKILL
    Hold 4
    Caption 'We check the file it wrote'; Quit
    TypeSlow 'Get-Content .claude/skills/spec-first/SKILL.md'; K '{ENTER}'; Hold 10
    TypeSlow 'clear'; K '{ENTER}'; Start-Sleep 1
    Launch 'A new session, so the new skill loads'
    Say 'The same rushed one-liner as F3. We don''t name the skill.' 'Add pagination to GET /tasks.'
    Caption 'The skill loaded by itself: a spec, then "Build it?" Nothing is built yet.'; Hold 8
    Fixes 'F4'
    ContextStep 'How much of Claude''s working memory the session used'
    UsageStep 'What it cost: time, tokens and money'
    RecStop
  }
  'F4b' {
    Prep 'demo/foundations'
    New-Item -ItemType Directory -Force "$T\.claude\skills\spec-first" | Out-Null
    [IO.File]::WriteAllText("$T\.claude\skills\spec-first\SKILL.md", (Get-Content "$ROOT\spec-first-SKILL.md" -Raw))
    Rec 'F4b-skill-build'
    Launch 'Step 2: a fresh session. The same rushed one-liner.'
    Say 'Step 2: a fresh session. The same rushed one-liner.' 'Add pagination to GET /tasks.'
    Caption 'SPEC'; Hold 8
    Say 'Step 3: build it, with Claude''s recommendations.' 'Build it, with your recommendations.'
    Caption 'BUILT'; Hold 6
    UsageStep 'END-USAGE'
    RecStop
  }
  'F7aLines' {
    Prep 'demo/bloated-agents'
    Rec 'F7a-lines'
    Caption 'LINES'
    TypeSlow 'Get-Content AGENTS.md | Select-Object -Skip 21 -First 11'; K '{ENTER}'; Hold 7
    RecStop
  }
  'F7bDiff' {
    Prep 'demo/bloated-agents'
    Copy-Item "$ROOT\clean-AGENTS.md" "$T\AGENTS.md" -Force
    TypeSlow '[Console]::OutputEncoding=[Text.Encoding]::UTF8; clear'; K '{ENTER}'; Start-Sleep 2
    Rec 'F7b-diff'
    Caption 'DIFF'
    TypeSlow 'git --no-pager diff --color=always AGENTS.md | Select-Object -Skip 24 -First 32'; K '{ENTER}'; Hold 7
    RecStop
  }
  'F56' {
    Prep 'demo/foundations'
    Copy-Item -Recurse -Force 'C:\Users\Welcome\Documents\GitHub\ai-ready-developers-workshop\managers\starter-repo\.claude\skills\handoff' "$T\.claude\skills\handoff"
    Rec 'F56-long-session'
    Launch 'Fresh session. Cost: $0.'
    $n = 0
    while ($true) {
      $j = Judge "F56-$n" 'Next: {send, caption} or {action: context|usage|compact|handoff|fresh|wait|done, caption, arg}.'
      $n++
      if ($j.action -eq 'done') { break }
      switch ($j.action) {
        'context' { Caption "MARK context $n"; Slash $j.caption '/context' 4; Caption "MARK context-shown $n"; Peek ([int]$(if ($j.arg) { $j.arg } else { 9 })) 8 }
        'usage'   { Caption "MARK usage $n"; Slash $j.caption '/usage' 4
                    Front; [GK]::SetCursorPos(900, 500) | Out-Null
                    for ($i = 0; $i -lt [int]$(if ($j.arg) { $j.arg } else { 6 }); $i++) { [GK]::mouse_event(0x0800, 0, 0, 120, [IntPtr]::Zero); Start-Sleep -m 60 }
                    [GK]::SetCursorPos(1700, 500) | Out-Null; Caption "MARK usage-shown $n"; Hold 6; K '{ESC}'; Start-Sleep 1 }
        'compact' { Caption "MARK compact $n"; Slash $j.caption '/compact' 5 }
        'handoff' { Caption "MARK handoff $n"; $script:sub = Get-Date; Slash $j.caption "/handoff $($j.arg)" 2; WaitTurn; Caption "MARK handoff-done $n" }
        'fresh'   { Caption "MARK fresh $n"; Quit; Launch $j.caption }
        'wait'    { Hold ([int]$j.arg) }
        default   { Caption "MARK say $n"; Say $j.caption $j.send; Caption "MARK said $n"; Hold 3 }
      }
    }
    RecStop
  }
  'F7a' {
    Prep 'demo/bloated-agents'; Rec 'F7a-bloated-agents'
    Caption 'F7a · This repo''s AGENTS.md is 114 lines long'; Hold 3
    Launch 'A fresh session. We type nothing.'
    ContextStep 'Before we type a word, the instruction file is already loaded' 0
    Fixes 'F7a'
    UsageStep 'The session so far: nothing asked yet'
    RecStop
  }
  'F7b' {
    Prep 'demo/bloated-agents'; Rec 'F7b-clean-agents'
    Caption 'F7b · Ask Claude to cut AGENTS.md down to what''s true and useful'; Hold 3
    Launch 'A fresh session'
    Say 'The cleanup prompt: keep only what Claude couldn''t work out from the repo.' $CLEAN
    Caption 'Claude shows the change before saving it'; Hold 8
    Fixes 'F7b'
    Caption 'A new session loads the shorter file'; Quit
    Launch 'A fresh session. We type nothing.'
    ContextStep 'The instruction file now costs far less' 0
    Fixes 'F7b-ctx'
    UsageStep 'The new session so far'
    RecStop
  }
}
Log ("DONE $Video (Claude worked {0:n0} s)" -f $script:workSecs)
