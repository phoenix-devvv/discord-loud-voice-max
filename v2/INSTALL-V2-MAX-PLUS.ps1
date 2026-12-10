# Discord Loud Voice v2 - MAX PLUS - Auto Installer
# Run as Administrator on Windows 10 / 11
# Right-click INSTALL-V2-MAX-PLUS.bat > Run as administrator
#
# Installs / downloads (all free, official sites only):
#  1. Equalizer APO 1.4.2 x64 - SourceForge
#  2. ReaPlugs 2.36 64-bit - reaper.fm (ReaComp, ReaXcomp, ReaFIR, ReaLimit)
#  3. LoudMax - loudmax.blogspot.com (manual download, script opens page)
#  4. TDR Nova 2.2.3 - tokyodawn.net (manual download, script opens page)
#  5. TDR Kotelnikov - tokyodawn.net (manual download, script opens page)
#  6. OTT 1.37 - xferrecords.com/freeware (manual download, script opens page)
#  7. Copies config-v2-MAX-PLUS.txt to Equalizer APO config (backs up old)
#
# NOTE: TDR / Xfer / LoudMax do not have stable direct download links,
# so the script opens their official pages for you to download.
# Do NOT download these from mirror / repack sites - they bundle malware.

$ErrorActionPreference = "Continue"

function Download-File($url, $out) {
    Write-Host "Downloading $url"
    try {
        Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing
        Write-Host "  OK: $((Get-Item $out).Length) bytes"
        return $true
    } catch {
        Write-Host "  FAILED: $_" -ForegroundColor Yellow
        return $false
    }
}

$work = "$env:TEMP\DiscordLoudVoiceV2"
New-Item -ItemType Directory -Force -Path $work | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins" | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins\ReaPlugs" | Out-Null

Write-Host ""
Write-Host "=== 1. Equalizer APO 1.4.2 ===" -ForegroundColor Cyan
$apoExe = "$work\EqualizerAPO-x64-1.4.2.exe"
if (Download-File "https://sourceforge.net/projects/equalizerapo/files/1.4.2/EqualizerAPO-x64-1.4.2.exe/download" $apoExe) {
    Start-Process -FilePath $apoExe -ArgumentList "/S" -Wait
    Write-Host "Equalizer APO installed." -ForegroundColor Green
}

Write-Host ""
Write-Host "=== 2. ReaPlugs 2.36 64-bit ===" -ForegroundColor Cyan
$reaplugs = "$work\reaplugs236_x64.exe"
if (Download-File "https://www.reaper.fm/files/6.x/reaplugs236_x64.exe" $reaplugs) {
    Start-Process -FilePath $reaplugs -ArgumentList "/S" -Wait
    Write-Host "ReaPlugs installed." -ForegroundColor Green
}

Write-Host ""
Write-Host "=== 3. Manual downloads - official pages opening now ===" -ForegroundColor Cyan
Write-Host "LoudMax: download VST2 64-bit, copy LoudMax64.dll to C:\Program Files\VSTPlugins\"
Start-Process "https://loudmax.blogspot.com"
Write-Host "TDR Nova: download, install VST2 64-bit"
Start-Process "https://www.tokyodawn.net/tdr-nova/"
Write-Host "TDR Kotelnikov: download, install VST2 64-bit"
Start-Process "https://www.tokyodawn.net/tdr-kotelnikov/"
Write-Host "OTT: download from Xfer freeware page, install VST2 64-bit if available"
Start-Process "https://xferrecords.com/freeware"
Write-Host "RNNoise (optional): search 'Noise Suppression for Voice werman' - 48 kHz only"

Write-Host ""
Write-Host "=== 4. Copy v2 MAX PLUS preset ===" -ForegroundColor Cyan
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configSrc = Join-Path $scriptDir "config-v2-MAX-PLUS.txt"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
if (Test-Path $configSrc) {
    if (Test-Path $apoConfig) {
        Copy-Item $apoConfig "$apoConfig.backup-v1-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force
        Write-Host "Backed up old config.txt (v1 saved)"
    }
    Copy-Item $configSrc $apoConfig -Force
    Write-Host "Copied v2 MAX PLUS preset to $apoConfig" -ForegroundColor Green
} else {
    Write-Host "config-v2-MAX-PLUS.txt not found next to this script." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "=== DONE - RESTART YOUR PC NOW ===" -ForegroundColor Green
Write-Host "Then:"
Write-Host " 1. Configurator > Capture devices > tick YOUR microphone only"
Write-Host " 2. Configuration Editor > add VSTs in order from VST-CHAIN-V2-SETTINGS.txt:"
Write-Host "    ReaFIR, TDR Nova, ReaComp, OTT, ReaXcomp, Kotelnikov, LoudMax, ReaLimit"
Write-Host " 3. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy"
Write-Host " 4. Mic Test: whisper, normal, shout - all should be loud, no crackle"
Write-Host ""
Write-Host "If v2 is too noisy: OTT Depth 30% -> 15%, second Preamp 12 -> 6 dB."
Write-Host "If v2 distorts: LoudMax Threshold -18 -> -12 dB."
Write-Host "v1 config.txt backup is in C:\Program Files\EqualizerAPO\config\"
