# v4 ULTRA LOUD CLEAR - Auto Installer - Run as Administrator
$ErrorActionPreference = "Continue"
function Download-File($url, $out) {
  Write-Host "Downloading $url"
  try { Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing; Write-Host "  OK: $((Get-Item $out).Length) bytes"; return $true }
  catch { Write-Host "  FAILED: $_" -ForegroundColor Yellow; return $false }
}
$work = "$env:TEMP\DiscordLoudVoiceV4"
New-Item -ItemType Directory -Force -Path $work | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins" | Out-Null
Write-Host "=== Equalizer APO 1.4.2 ===" -ForegroundColor Cyan
$apoExe = "$work\EqualizerAPO-x64-1.4.2.exe"
if (Download-File "https://sourceforge.net/projects/equalizerapo/files/1.4.2/EqualizerAPO-x64-1.4.2.exe/download" $apoExe) {
  Start-Process -FilePath $apoExe -ArgumentList "/S" -Wait; Write-Host "Equalizer APO installed." -ForegroundColor Green
}
Write-Host "=== ReaPlugs 2.36 64-bit ===" -ForegroundColor Cyan
$reaplugs = "$work\reaplugs236_x64.exe"
if (Download-File "https://www.reaper.fm/files/6.x/reaplugs236_x64.exe" $reaplugs) {
  Start-Process -FilePath $reaplugs -ArgumentList "/S" -Wait; Write-Host "ReaPlugs installed." -ForegroundColor Green
}
Write-Host "=== Manual DLLs - official pages ===" -ForegroundColor Cyan
Start-Process "https://loudmax.blogspot.com"
Start-Process "https://www.tokyodawn.net/tdr-nova/"
Start-Process "https://www.tokyodawn.net/tdr-kotelnikov/"
Start-Process "https://xferrecords.com/freeware"
Write-Host "Download VST2 64-bit LoudMax, TDR Nova, Kotelnikov, OTT to C:\Program Files\VSTPlugins\"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configSrc = Join-Path $scriptDir "config-v4-ULTRA-LOUD.txt"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
if (Test-Path $configSrc) {
  if (Test-Path $apoConfig) { Copy-Item $apoConfig "$apoConfig.backup-v4-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force }
  Copy-Item $configSrc $apoConfig -Force; Write-Host "Copied v4 ULTRA LOUD preset to $apoConfig" -ForegroundColor Green
}
Write-Host "=== DONE - RESTART PC ===" -ForegroundColor Green
Write-Host "Configurator > Capture > tick mic only. Editor > add VSTs in order from VST-CHAIN-V4-SETTINGS.txt"
Write-Host "Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy, Mic Test"
