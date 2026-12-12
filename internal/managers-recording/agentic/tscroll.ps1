param([int]$pre = 0, [int]$n = 20, [int]$ms = 450, [double]$startHold = 1.5, [string]$pauses = '')
. "$PSScriptRoot\agt.ps1" 2>$null
Front; [GK]::SetCursorPos(900, 500) | Out-Null
for ($i = 0; $i -lt [Math]::Abs($pre); $i++) { $d = if ($pre -gt 0) { [uint32]4294967176 } else { 120 }; [GK]::mouse_event(0x0800, 0, 0, $d, [IntPtr]::Zero); Start-Sleep -m 30 }
$p = @{}; foreach ($x in ($pauses -split ',' | ? { $_ })) { $k, $v = $x -split ':'; $p[[int]$k] = [double]$v }
Start-Sleep -m ([int]($startHold * 1000))
for ($i = 0; $i -lt $n; $i++) { [GK]::mouse_event(0x0800, 0, 0, [uint32]4294967176, [IntPtr]::Zero); Start-Sleep -m $ms; if ($p.ContainsKey($i + 1)) { Start-Sleep -m ([int]($p[$i + 1] * 1000)) } }
[GK]::SetCursorPos(1700, 500) | Out-Null
