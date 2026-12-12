# Agentic AI recording library (from the Foundations one) (Claude Code CLI in Cursor's terminal, panel maximized).
# Dot-source after setting $NAME-independent globals; use Rec/Caption/Say/Slash/Fresh/Stop.
$ErrorActionPreference = 'Stop'
$ROOT = 'C:\Users\Welcome\Documents\taskflow-agentic'
$T = 'C:\Users\Welcome\Documents\taskflow-foundations\taskflow'; $FL = "$ROOT\flags"; $VD = "$ROOT\videos"; $LOG = "$ROOT\rec-log.txt"
Add-Type @'
using System; using System.Text; using System.Runtime.InteropServices;
public static class GK {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, IntPtr e);
}
'@
Add-Type -Path "$PSScriptRoot\SendIn.cs"
[GK]::SetProcessDPIAware() | Out-Null
$H = [IntPtr][int64](Get-Content "C:\Users\Welcome\Documents\taskflow-foundations\window.txt")
function Title { $s = New-Object Text.StringBuilder 300; [GK]::GetWindowText($H, $s, 300) | Out-Null; $s.ToString() }
if ((Title) -notmatch 'taskflow') { throw "window $H is not the taskflow window: $(Title)" }
function Log($m) { "[{0}] {1}" -f (Get-Date -Format HH:mm:ss), $m | Add-Content $LOG -Encoding utf8 }
function Front { for ($i = 0; $i -lt 20 -and [GK]::GetForegroundWindow() -ne $H; $i++) { [SI]::Combo([uint16[]]@(), [uint16]0x87); [GK]::SetForegroundWindow($H) | Out-Null; Start-Sleep -m 250 }; if ([GK]::GetForegroundWindow() -ne $H) { throw 'taskflow not in front' } }
$SPECIAL = @{ '{F1}' = @(@(), 0x70); '{ENTER}' = @(@(), 0x0D); '{ESC}' = @(@(), 0x1B); '{BACKSPACE}' = @(@(), 0x08); '^c' = @(@(0x11), 0x43); '^l' = @(@(0x11), 0x4C); '{UP}' = @(@(), 0x26); '{DOWN}' = @(@(), 0x28); '^v' = @(@(0x11), 0x56) }
function K([string]$k) { Front; if ($SPECIAL.ContainsKey($k)) { $s = $SPECIAL[$k]; [SI]::Combo([uint16[]]$s[0], [uint16]$s[1]) } else { [SI]::Text($k) } }
function Palette([string]$cmd) { K '{F1}'; Start-Sleep -m 900; K $cmd; Start-Sleep -m 1000; K '{ENTER}'; Start-Sleep -m 900 }
function TypeSlow([string]$line) { for ($j = 0; $j -lt $line.Length; $j += 5) { K $line.Substring($j, [Math]::Min(5, $line.Length - $j)); Start-Sleep -m 30 } }
# Multi-line prompt for the CLI: a trailing backslash + Enter makes a new line.
function TypePrompt([string]$p) {
  $lines = ($p -replace "`r", '') -split "`n"
  for ($i = 0; $i -lt $lines.Count; $i++) {
    TypeSlow $lines[$i]
    if ($i -lt $lines.Count - 1) { K '\'; Start-Sleep -m 80; K '{ENTER}'; Start-Sleep -m 120 }
  }
  Start-Sleep -m 900
}
# ---- recording, steps (captions) and cuts ----
function Sec { ((Get-Date) - $script:recT0).TotalSeconds }
function F([double]$x) { $x.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture) }
function Caption([string]$text) { if ($script:recT0) { "{0}`t{1}" -f (F (Sec)), $text | Add-Content "$VD\$script:recName.steps" -Encoding utf8 }; Log "  caption: $text" }
function Cut([double]$a, [double]$b, [string]$kind = 'judge', [double]$work = 0) { if ($script:recT0 -and $b - $a -gt 4) { "{0} {1} {2} {3}" -f (F $a), (F $b), $kind, (F $work) | Add-Content "$VD\$script:recName.cuts" } }
function Rec([string]$name) {
  New-Item -ItemType Directory -Force $VD, $FL | Out-Null
  Remove-Item "$VD\$name.cuts", "$VD\$name.steps", "$VD\$name.mkv" -ErrorAction SilentlyContinue
  $psi = New-Object System.Diagnostics.ProcessStartInfo 'ffmpeg'
  $psi.Arguments = "-hide_banner -loglevel error -f gdigrab -framerate 15 -offset_x 0 -offset_y 0 -video_size 1920x1080 -draw_mouse 0 -i desktop -c:v libx264 -preset ultrafast -crf 20 -pix_fmt yuv420p -y `"$VD\$name.mkv`""
  $psi.UseShellExecute = $false; $psi.RedirectStandardInput = $true; $psi.CreateNoWindow = $true
  $script:rec = [System.Diagnostics.Process]::Start($psi); $script:recT0 = Get-Date; $script:recName = $name
  Log "RECORDING $name"; Start-Sleep 2
}
function RecStop {
  if ($script:rec) {
    Start-Sleep 5
    try { $script:rec.StandardInput.Write('q'); $script:rec.StandardInput.Flush() } catch {}
    if (-not $script:rec.WaitForExit(20000)) { $script:rec.Kill(); Log '  ffmpeg had to be killed' }
    $script:rec = $null; $script:recT0 = $null; Log 'recording stopped'
  }
}
# ---- Claude turns ----
function Events([datetime]$from) {
  if (-not (Test-Path "$FL\events.log")) { return @() }
  $ms = [DateTimeOffset]::new($from).ToUnixTimeMilliseconds()
  @(Get-Content "$FL\events.log" | % { $p = $_ -split ' ', 3; if ($p.Count -ge 2 -and [int64]$p[1] -ge $ms) { [pscustomobject]@{ n = $p[0]; t = [DateTimeOffset]::FromUnixTimeMilliseconds([int64]$p[1]).LocalDateTime } } })
}
function WaitTurn([int]$maxMin = 30) {
  $t0 = Get-Date
  while ($true) {
    if (((Get-Date) - $t0).TotalMinutes -gt $maxMin) { Log 'TIMEOUT'; throw 'timeout' }
    $ev = Events $script:sub
    if (@($ev | ? n -eq 'ask').Count) { Log '  CLICK NEEDED: Claude is asking for approval' }
    $stops = @($ev | ? n -eq 'stop')
    if ($stops.Count) {
      $st = ($stops | sort t)[-1].t
      $later = @($ev | ? { $_.n -in 'tool', 'pre' -and $_.t -gt $st })
      if (-not $later.Count -and ((Get-Date) - $st).TotalSeconds -gt 6) { break }
    }
    Start-Sleep -m 500
  }
  $secs = ($st - $script:sub).TotalSeconds
  $script:workSecs += $secs
  Log ("  Claude finished in {0:n0} s" -f $secs)
  if ($script:recT0) { $a = ($script:sub - $script:recT0).TotalSeconds + 6; Start-Sleep 2; $b = (Sec) - 0.3; Cut $a $b 'work' $secs }
}
# Type a prompt and send it. The caption goes up as typing starts.
# True when the bottom input line of the Claude TUI has text after the > prompt.
Add-Type -AssemblyName System.Drawing
function InputHasText {
  $bmp = New-Object System.Drawing.Bitmap 1920, 1000; $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen(0, 0, 0, 0, $bmp.Size)
  $seps = @()
  for ($y = 60; $y -lt 1000; $y++) {
    $a = $bmp.GetPixel(300, $y); $b = $bmp.GetPixel(1000, $y); $c = $bmp.GetPixel(1800, $y)
    if ($a.R -gt 90 -and $a.ToArgb() -eq $b.ToArgb() -and $b.ToArgb() -eq $c.ToArgb() -and ($seps.Count -eq 0 -or $y - $seps[-1] -gt 3)) { $seps += $y }
  }
  $n = 0
  if ($seps.Count -ge 2) {
    $top = $seps[-2] + 4; $bot = $seps[-1] - 4
    for ($y = $top; $y -lt $bot; $y += 2) { for ($x = 50; $x -lt 1880; $x += 2) { $px = $bmp.GetPixel($x, $y); if ($px.R + $px.G + $px.B -gt 420) { $n++ } } }
  }
  $g.Dispose(); $bmp.Dispose()
  $script:lastSeps = ($seps -join ',')
  $n -gt 15
}
function Say([string]$caption, [string]$p) {
  Caption $caption; TypePrompt $p
  if (-not (InputHasText)) { Log 'ABORT: the prompt is not in the input box; not pressing Enter'; throw 'empty input' }
  $script:sub = Get-Date; K '{ENTER}'
  $t0 = Get-Date
  while (-not @(Events $script:sub | ? n -eq 'submit').Count) {
    if (((Get-Date) - $t0).TotalSeconds -gt 10) { throw 'not submitted' }
    Start-Sleep -m 300
  }
  WaitTurn
}
# Type a lead-in, paste a file from the clipboard, submit, wait.
function SayPaste([string]$caption, [string]$lead, [string]$file) {
  Caption $caption; Set-Clipboard -Value (Get-Content -Raw $file); TypeSlow $lead; Start-Sleep -m 300; K '^v'; Start-Sleep -m 1200
  $script:sub = Get-Date; K '{ENTER}'
  $t0 = Get-Date
  while (-not @(Events $script:sub | ? n -eq 'submit').Count) { if (((Get-Date) - $t0).TotalSeconds -gt 10) { throw 'not submitted' }; Start-Sleep -m 300 }
  WaitTurn
}
# A slash command (no hooks fire): type, Enter, hold.
function Slash([string]$caption, [string]$cmd, [int]$hold = 9) { Caption $caption; TypeSlow $cmd; Start-Sleep -m 700; if (-not (InputHasText)) { Log 'ABORT: slash command not in the input box'; throw 'empty input' }; K '{ENTER}'; Start-Sleep $hold }
function Esc2 { K '{ESC}'; Start-Sleep -m 600 }
# Start Claude in the terminal (the `claude` function is defined off camera).
function Launch([string]$caption) {
  Caption $caption; TypeSlow 'claude'; K '{ENTER}'; Start-Sleep 7
}
function Quit { K '{ESC}'; Start-Sleep -m 400; TypeSlow '/exit'; Start-Sleep -m 500; K '{ENTER}'; Start-Sleep 3; TypeSlow 'clear'; K '{ENTER}'; Start-Sleep 1 }
function Hold([int]$s) { Start-Sleep $s }
# ---- reading the session and asking for a judgement ----
$JD = "$ROOT\judge"
function Proj { $pat = if ($env:REC_PROJ) { $env:REC_PROJ } else { '*taskflow-foundations-taskflow' }; (Get-ChildItem "$env:USERPROFILE\.claude\projects" -Directory | ? Name -like $pat | select -First 1).FullName }
function LastText {
  $f = Get-ChildItem "$(Proj)\*.jsonl" | sort LastWriteTime | select -Last 1
  if (-not $f) { return "" }
  $txt = ''
  foreach ($l in (Get-Content $f.FullName -Encoding utf8)) {
    try { $j = $l | ConvertFrom-Json } catch { continue }
    if ($j.type -eq 'assistant') { foreach ($c in $j.message.content) { if ($c.type -eq 'text') { $txt = $c.text } } }
  }
  $txt
}
function Git([string]$a) { (& git.exe -C $T @($a -split ' ') 2>&1) -join "`n" }
# Pause (cut from the video) until a judgement file arrives: { caption, send, slash, done }
function Judge([string]$id, [string]$q) {
  New-Item -ItemType Directory -Force $JD | Out-Null
  $ans = "$JD\$id.json"; Remove-Item $ans -ErrorAction SilentlyContinue
  "# $id`n`n$q`n`n## Claude's last reply`n`n$(LastText)`n`n## git`n`n$(Git 'status --short')`n$(Git 'diff --stat')" | Set-Content "$JD\$id.ask.md" -Encoding utf8
  Log "JUDGE $id : $q"; $w0 = Get-Date
  while (-not (Test-Path $ans)) { if (((Get-Date) - $w0).TotalMinutes -gt 30) { throw 'judge timeout' }; Start-Sleep 2 }
  Start-Sleep 1
  if ($script:recT0) { Cut (($w0 - $script:recT0).TotalSeconds + 0.3) ((Sec) - 0.3) }
  Get-Content $ans -Raw -Encoding utf8 | ConvertFrom-Json
}
# Scroll the terminal up by n wheel notches (to show the top of a long output), hold, then back down.
function Peek([int]$n, [int]$hold = 7) {
  Front; [GK]::SetCursorPos(900, 500) | Out-Null
  for ($i = 0; $i -lt $n; $i++) { [GK]::mouse_event(0x0800, 0, 0, 120, [IntPtr]::Zero); Start-Sleep -m 50 }
  Start-Sleep $hold
  for ($i = 0; $i -lt $n + 5; $i++) { [GK]::mouse_event(0x0800, 0, 0, [uint32]4294967176, [IntPtr]::Zero); Start-Sleep -m 30 }
  [GK]::SetCursorPos(1700, 500) | Out-Null; Start-Sleep 1
}
function Reset([string]$branch) {
  Git "switch -q $branch" | Out-Null; Git 'restore .' | Out-Null; Git 'clean -fdq' | Out-Null
  if (Git 'status --short') { throw "tree not clean: $(Git 'status --short')" }
}
# Off camera: leave any session, reset the repo, clear the screen.
function Prep([string]$branch) { Quit; Reset $branch; TypeSlow 'clear'; K '{ENTER}'; Start-Sleep 1; [GK]::SetCursorPos(1700, 500) | Out-Null }
function ContextStep([string]$caption, [int]$peek = 9) { Slash $caption '/context' 3; Peek $peek 8 }
function UsageStep([string]$caption) {
  Slash $caption '/usage' 4
  Front; [GK]::SetCursorPos(900, 500) | Out-Null
  for ($i = 0; $i -lt 6; $i++) { [GK]::mouse_event(0x0800, 0, 0, 120, [IntPtr]::Zero); Start-Sleep -m 60 }
  [GK]::SetCursorPos(1700, 500) | Out-Null; Caption 'END'; Start-Sleep 8
}

# ---- windows: terminal (Cursor) or browser (Chrome) in front ----
$CH = [IntPtr]263168
function Click([int]$x, [int]$y) { [GK]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -m 150; [GK]::mouse_event(2, 0, 0, 0, [IntPtr]::Zero); [GK]::mouse_event(4, 0, 0, 0, [IntPtr]::Zero); Start-Sleep -m 600 }
function ToTerm { [GK]::ShowWindow($CH, 6) | Out-Null; Start-Sleep -m 400; [GK]::ShowWindow($H, 9) | Out-Null; [GK]::ShowWindow($H, 3) | Out-Null; Start-Sleep -m 400; Front; [GK]::SetCursorPos(1700, 500) | Out-Null }
function ToBrowser { [GK]::ShowWindow($H, 6) | Out-Null; Start-Sleep -m 400; [GK]::ShowWindow($CH, 9) | Out-Null; [GK]::ShowWindow($CH, 3) | Out-Null; Start-Sleep -m 500
  if ([GK]::GetForegroundWindow() -ne $CH) { Click 1158 1056 }; if ([GK]::GetForegroundWindow() -ne $CH) { throw 'chrome not in front' }; [GK]::SetCursorPos(1915, 600) | Out-Null }
