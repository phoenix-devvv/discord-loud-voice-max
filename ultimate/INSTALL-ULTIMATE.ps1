# Discord Loud Voice - ULTIMATE PACK - Menu Installer
# Run as Administrator on Windows 10 / 11
# Right-click INSTALL-ULTIMATE.bat > Run as administrator
# Menu: pick 1-7, it installs Equalizer APO + ReaPlugs and copies that preset.

$ErrorActionPreference = "Continue"

Write-Host ""
Write-Host "==============================================" -ForegroundColor Cyan
Write-Host "  DISCORD LOUD VOICE - ULTIMATE PACK" -ForegroundColor Cyan
Write-Host "  7 presets - loud, but clear, never distorted" -ForegroundColor Cyan
Write-Host "==============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  1 - Clear Peak      (recommended, daily use)"
Write-Host "  2 - Max Loud        (loudest, squashed)"
Write-Host "  3 - Broadcast Radio (warm, hosting)"
Write-Host "  4 - Gaming Shout    (shouts don't clip)"
Write-Host "  5 - Quiet Mic / Whisper (very quiet mic)"
Write-Host "  6 - Deep Warm Bass  (deep voice)"
Write-Host "  7 - Crisp Studio Air (recording, clear)"
Write-Host ""
$choice = Read-Host "Pick a preset 1-7 (default 1)"
if ([string]::IsNullOrWhiteSpace($choice)) { $choice = "1" }

$map = @{
  "1" = "01-clear-peak"
  "2" = "02-max-loud"
  "3" = "03-broadcast-radio"
  "4" = "04-gaming-shout"
  "5" = "05-quiet-mic-whisper"
  "6" = "06-deep-warm-bass"
  "7" = "07-crisp-studio-air"
}
if (-not $map.ContainsKey($choice)) {
  Write-Host "Invalid choice, using 1 - Clear Peak" -ForegroundColor Yellow
  $choice = "1"
}
$presetDir = $map[$choice]
Write-Host ""
Write-Host "You picked: $choice - $presetDir" -ForegroundColor Green

function Download-File($url, $out) {
  Write-Host "Downloading $url"
  try { Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing; Write-Host "  OK: $((Get-Item $out).Length) bytes"; return $true }
  catch { Write-Host "  FAILED: $_" -ForegroundColor Yellow; return $false }
}

$work = "$env:TEMP\DiscordLoudVoiceUltimate"
New-Item -ItemType Directory -Force -Path $work | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins" | Out-Null

Write-Host ""
Write-Host "=== Equalizer APO 1.4.2 ===" -ForegroundColor Cyan
$apoExe = "$work\EqualizerAPO-x64-1.4.2.exe"
if (Download-File "https://sourceforge.net/projects/equalizerapo/files/1.4.2/EqualizerAPO-x64-1.4.2.exe/download" $apoExe) {
  Start-Process -FilePath $apoExe -ArgumentList "/S" -Wait
  Write-Host "Equalizer APO installed." -ForegroundColor Green
}
Write-Host ""
Write-Host "=== ReaPlugs 2.36 64-bit ===" -ForegroundColor Cyan
$reaplugs = "$work\reaplugs236_x64.exe"
if (Download-File "https://www.reaper.fm/files/6.x/reaplugs236_x64.exe" $reaplugs) {
  Start-Process -FilePath $reaplugs -ArgumentList "/S" -Wait
  Write-Host "ReaPlugs installed." -ForegroundColor Green
}
Write-Host ""
Write-Host "=== Manual DLLs - official pages opening ===" -ForegroundColor Cyan
Start-Process "https://loudmax.blogspot.com"
Start-Process "https://www.tokyodawn.net/tdr-nova/"
Start-Process "https://xferrecords.com/freeware"
Write-Host "Download VST2 64-bit from each, install to C:\Program Files\VSTPlugins\"

Write-Host ""
Write-Host "=== Copying preset $presetDir ===" -ForegroundColor Cyan
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configSrc = Join-Path $scriptDir "presets\$presetDir\config.txt"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
if (Test-Path $configSrc) {
  if (Test-Path $apoConfig) {
    Copy-Item $apoConfig "$apoConfig.backup-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force
    Write-Host "Backed up old config.txt"
  }
  Copy-Item $configSrc $apoConfig -Force
  Write-Host "Copied $presetDir config to $apoConfig" -ForegroundColor Green
  Write-Host "VST settings for this preset are in: presets\$presetDir\VST-SETTINGS.txt"
} else {
  Write-Host "config.txt not found at $configSrc" -ForegroundColor Red
}

Write-Host ""
Write-Host "=== DONE - RESTART YOUR PC NOW ===" -ForegroundColor Green
Write-Host "Then: Configurator > Capture devices > tick YOUR microphone only"
Write-Host "Editor > add VSTs from presets\$presetDir\VST-SETTINGS.txt"
Write-Host "Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy, Mic Test"
Write-Host "To switch preset later, run this installer again and pick another number."
