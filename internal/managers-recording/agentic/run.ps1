# One recorded (or unrecorded) Claude session, driven by judge files: run.ps1 -Id V1 [-Rec name]
param([string]$Id, [string]$RecName = '', [switch]$NoLaunch)
. "$PSScriptRoot\agt.ps1"
$script:workSecs = 0
function Shot([string]$tag) { $d = "$VD\shots"; New-Item -ItemType Directory -Force $d | Out-Null
  $bmp = New-Object System.Drawing.Bitmap 1920, 1080; $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen(0, 0, 0, 0, $bmp.Size); $bmp.Save("$d\$Id-$tag.png"); $g.Dispose(); $bmp.Dispose(); Log "  shot $Id-$tag" }
ToTerm
if ($RecName) { Rec $RecName }
if (-not $NoLaunch) { Launch 'MARK launch' }
$n = 0
while ($true) {
  $j = Judge "$Id-$n" 'Next: {send, caption} or {action: slash|usage|context|shot|term|browser|fresh|quit|wait|key|done, caption, arg}.'
  $n++
  if ($j.action -eq 'done') { break }
  switch ($j.action) {
    'slash'   { Caption "MARK slash $n"; Slash $j.caption $j.arg ([int]$(if ($j.hold) { $j.hold } else { 4 })) }
    'usage'   { Slash "MARK usage $n" '/usage' 4; Front; [GK]::SetCursorPos(900, 500) | Out-Null
                for ($i = 0; $i -lt [int]$(if ($j.arg) { $j.arg } else { 6 }); $i++) { [GK]::mouse_event(0x0800, 0, 0, 120, [IntPtr]::Zero); Start-Sleep -m 60 }
                [GK]::SetCursorPos(1700, 500) | Out-Null; Start-Sleep 2; Shot "usage$n"; Hold 2; K '{ESC}'; Start-Sleep 1 }
    'context' { Slash "MARK context $n" '/context' 4; Shot "context$n"; Peek ([int]$(if ($j.arg) { $j.arg } else { 9 })) 4 }
    'shot'    { Shot "s$n" }
    'term'    { ToTerm; Caption "MARK term $n" }
    'browser' { ToBrowser; Caption "MARK browser $n" }
    'key'     { K $j.arg; Start-Sleep 1 }
    'type'    { if ($j.caption) { Caption $j.caption }; TypeSlow $j.arg; Start-Sleep -m 400; K '{ENTER}'; Hold ([int]$(if ($j.hold) { $j.hold } else { 2 })) }
    'paste'   { Caption "MARK say $n"; SayPaste $j.caption $j.send $j.arg; Caption "MARK said $n"; Hold 2 }
    'fresh'   { Caption "MARK fresh $n"; Quit; Launch 'MARK launch' }
    'quit'    { Quit }
    'wait'    { Hold ([int]$j.arg) }
    default   { Caption "MARK say $n"; Say $j.caption $j.send; Caption "MARK said $n"; Hold 2 }
  }
}
if ($RecName) { RecStop }
Log ("DONE $Id (Claude worked {0:n0} s)" -f $script:workSecs)
