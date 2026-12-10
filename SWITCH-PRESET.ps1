# SWITCH-PRESET - Switch Discord mic preset in 10 seconds, no reinstall
# Run as Administrator. Does NOT reinstall Equalizer APO.
$ErrorActionPreference = "Continue"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$presets = @(
  @{ N="1"; Name="v1 MAX (Preamp +18, ~+30 dB)"; File="config.txt" },
  @{ N="2"; Name="v1 Balanced (Preamp +10, safe fallback)"; File="Discord-Loud-Balanced.txt" },
  @{ N="3"; Name="v2 MAX PLUS (~+40 dB, most squashed)"; File="v2\config-v2-MAX-PLUS.txt" },
  # FIX 2026-12-10: option 4 used to point to v3\config-v3-CLEAR-PEAK.txt, which does
  # NOT exist on GitHub (there is no standalone v3/ folder in the repo - v3 lives
  # locally only). It now points to ultimate\presets\01-clear-peak\config.txt,
  # which is the same v3 Clear Peak preset, and exists in every GitHub clone.
  @{ N="4"; Name="v3 CLEAR PEAK / 01 Clear Peak (~+25 dB, RECOMMENDED daily)"; File="ultimate\presets\01-clear-peak\config.txt" },
  @{ N="5"; Name="02 Max Loud (~+40 dB)"; File="ultimate\presets\02-max-loud\config.txt" },
  @{ N="6"; Name="03 Broadcast Radio (warm, hosting)"; File="ultimate\presets\03-broadcast-radio\config.txt" },
  @{ N="7"; Name="04 Gaming Shout (shouts don't clip)"; File="ultimate\presets\04-gaming-shout\config.txt" },
  @{ N="8"; Name="05 Quiet Mic / Whisper"; File="ultimate\presets\05-quiet-mic-whisper\config.txt" },
  @{ N="9"; Name="06 Deep Warm Bass"; File="ultimate\presets\06-deep-warm-bass\config.txt" },
  @{ N="10"; Name="07 Crisp Studio Air"; File="ultimate\presets\07-crisp-studio-air\config.txt" },
  @{ N="11"; Name="v4 ULTRA LOUD CLEAR / 08 (~+48 dB, louder than v2, clear)"; File="v4\config-v4-ULTRA-LOUD.txt" },
  @{ N="12"; Name="v5 MAXIMUM LOUDNESS / 09 (~+58 dB, absolute maximum)"; File="v5\config-v5-MAXIMUM-LOUD.txt" },
  @{ N="13"; Name="v6 ADVANCED SMART / 10 (~+52 dB, loud + smart, less squashed)"; File="v6\config-v6-ADVANCED.txt" },
  @{ N="14"; Name="v7 STREAMER LOW-LATENCY / 11 (~+42 dB, streaming + Discord, low CPU)"; File="v7\config-v7-STREAMER.txt" }
)
Write-Host "=== Discord Loud Voice - Switch Preset ===" -ForegroundColor Cyan
Write-Host "Equalizer APO must already be installed. This does NOT reinstall it."
if (-not (Test-Path $apoConfig)) { Write-Host "Equalizer APO config not found at $apoConfig - is Equalizer APO installed?" -ForegroundColor Red; pause; exit }
foreach ($p in $presets) { Write-Host "$($p.N). $($p.Name)" }
Write-Host "0. Restore backup (undo last switch)"
$choice = Read-Host "Pick 0-14"
if ($choice -eq "0") {
  $backup = Get-ChildItem "C:\Program Files\EqualizerAPO\config\config.txt.backup-*.txt" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if ($backup) { Copy-Item $backup.FullName $apoConfig -Force; Write-Host "Restored $($backup.Name)" -ForegroundColor Green } else { Write-Host "No backup found." -ForegroundColor Yellow }
  pause; exit
}
$sel = $presets | Where-Object { $_.N -eq $choice }
if (-not $sel) { Write-Host "Invalid choice." -ForegroundColor Red; pause; exit }
$src = Join-Path $scriptDir $sel.File
if (-not (Test-Path $src)) { Write-Host "Preset file not found: $src - did you copy the whole repo folder?" -ForegroundColor Red; pause; exit }
Copy-Item $apoConfig "$apoConfig.backup-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force
Copy-Item $src $apoConfig -Force
Write-Host "Switched to: $($sel.Name)" -ForegroundColor Green
Write-Host "Config copied to $apoConfig"
Write-Host "Changes are live in 0.5-1.5 seconds. No restart needed."
Write-Host "Note: VST settings in the Editor do NOT change automatically - if the new preset uses different OTT / LoudMax values, update them from its VST-SETTINGS.txt in the Editor."
pause
