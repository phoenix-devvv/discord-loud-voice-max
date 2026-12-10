# v7 STREAMER LOW-LATENCY - Installer - Run as Administrator
# IMPORTANT: Does NOT reinstall Equalizer APO if it is already installed.
$ErrorActionPreference = "Continue"
function Download-File($url, $out) {
  Write-Host "Downloading $url"
  try { Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing; Write-Host "  OK: $((Get-Item $out).Length) bytes"; return $true }
  catch { Write-Host "  FAILED: $_" -ForegroundColor Yellow; return $false }
}
$work = "$env:TEMP\DiscordLoudVoiceV7"
New-Item -ItemType Directory -Force -Path $work | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins" | Out-Null
if (Test-Path "C:\Program Files\EqualizerAPO\Editor.exe") {
  Write-Host "Equalizer APO already installed - SKIPPING reinstall." -ForegroundColor Green
} else {
  Write-Host "Equalizer APO not found - installing 1.4.2..." -ForegroundColor Cyan
  $apoExe = "$work\EqualizerAPO-x64-1.4.2.exe"
  if (Download-File "https://sourceforge.net/projects/equalizerapo/files/1.4.2/EqualizerAPO-x64-1.4.2.exe/download" $apoExe) {
    Start-Process -FilePath $apoExe -ArgumentList "/S" -Wait
  }
}
Write-Host "=== ReaPlugs 2.36 64-bit ===" -ForegroundColor Cyan
if (Test-Path "C:\Program Files\VSTPlugins\ReaPlugs\reacomp-standalone.dll") {
  Write-Host "ReaPlugs already installed - SKIPPING." -ForegroundColor Green
} else {
  $reaplugs = "$work\reaplugs236_x64.exe"
  if (Download-File "https://www.reaper.fm/files/6.x/reaplugs236_x64.exe" $reaplugs) {
    Start-Process -FilePath $reaplugs -ArgumentList "/S" -Wait
  }
}
Write-Host "=== Manual DLLs - official pages ===" -ForegroundColor Cyan
Start-Process "https://loudmax.blogspot.com"
Start-Process "https://www.tokyodawn.net/tdr-nova/"
Start-Process "https://xferrecords.com/freeware"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configSrc = Join-Path $scriptDir "config-v7-STREAMER.txt"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
if (Test-Path $configSrc) {
  if (Test-Path $apoConfig) { Copy-Item $apoConfig "$apoConfig.backup-v7-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force }
  Copy-Item $configSrc $apoConfig -Force; Write-Host "Copied v7 STREAMER preset to $apoConfig" -ForegroundColor Green
}
Write-Host "=== DONE - RESTART PC ===" -ForegroundColor Green
Write-Host "Configurator > Capture > tick mic only. Editor > add VSTs in order from VST-CHAIN-V7-SETTINGS.txt"
Write-Host "v7 is low-latency: 1 compressor, OTT 15%, NO multiband stage. Do NOT add a second compressor back."
