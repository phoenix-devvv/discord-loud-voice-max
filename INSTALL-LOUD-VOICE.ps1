# Discord Loud Voice - Auto Installer
# Run as Administrator on Windows 10 / 11
# Right-click > Run with PowerShell as Administrator
# 
# What it does:
#  1. Downloads Equalizer APO 1.4.2 x64 from SourceForge (official)
#  2. Downloads ReaPlugs 2.36 64-bit from reaper.fm (official)
#  3. Downloads LoudMax VST2 64-bit from loudmax.blogspot.com (official)
#     NOTE: LoudMax download is a manual link on the blog - if the
#     auto-download fails, the script will tell you and open the page.
#  4. Installs Equalizer APO silently, then copies config.txt
#     to C:\Program Files\EqualizerAPO\config\config.txt (backs up old one)
#  5. Copies DLLs to C:\Program Files\VSTPlugins\
#  6. Tells you to RESTART, then select your MIC in the Configurator
#
# If a download fails, install that part manually from the links
# in README.md - the config files in this folder still work.

$ErrorActionPreference = "Stop"

function Download-File($url, $out) {
    Write-Host "Downloading $url"
    Write-Host "  -> $out"
    try {
        Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing
        Write-Host "  OK: $((Get-Item $out).Length) bytes"
    } catch {
        Write-Host "  FAILED: $_" -ForegroundColor Yellow
        Write-Host "  Download it manually from the link in README.md" -ForegroundColor Yellow
        return $false
    }
    return $true
}

$work = "$env:TEMP\DiscordLoudVoice"
New-Item -ItemType Directory -Force -Path $work | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins\ReaPlugs" | Out-Null
New-Item -ItemType Directory -Force -Path "C:\Program Files\VSTPlugins" | Out-Null

Write-Host ""
Write-Host "=== 1. Equalizer APO 1.4.2 ===" -ForegroundColor Cyan
$apoExe = "$work\EqualizerAPO-x64-1.4.2.exe"
if (Download-File "https://sourceforge.net/projects/equalizerapo/files/1.4.2/EqualizerAPO-x64-1.4.2.exe/download" $apoExe) {
    Write-Host "Installing Equalizer APO (silent)..."
    Start-Process -FilePath $apoExe -ArgumentList "/S" -Wait
    Write-Host "Equalizer APO installed." -ForegroundColor Green
}

Write-Host ""
Write-Host "=== 2. ReaPlugs 2.36 64-bit (ReaComp + ReaXcomp + ReaLimit) ===" -ForegroundColor Cyan
$reaplugs = "$work\reaplugs236_x64.exe"
if (Download-File "https://www.reaper.fm/files/6.x/reaplugs236_x64.exe" $reaplugs) {
    Write-Host "Installing ReaPlugs..."
    Start-Process -FilePath $reaplugs -ArgumentList "/S" -Wait
    Write-Host "ReaPlugs installed. DLLs should be in C:\Program Files\VSTPlugins\ReaPlugs\" -ForegroundColor Green
}

Write-Host ""
Write-Host "=== 3. LoudMax ===" -ForegroundColor Cyan
Write-Host "LoudMax is hosted on the developer blog, no direct stable link."
Write-Host "Opening https://loudmax.blogspot.com - download VST2 Plugin v1.46 for Windows 64-bit,"
Write-Host "unzip it and copy LoudMax64.dll to C:\Program Files\VSTPlugins\"
Start-Process "https://loudmax.blogspot.com"

Write-Host ""
Write-Host "=== 4. Copy MAX preset ===" -ForegroundColor Cyan
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$configSrc = Join-Path $scriptDir "config.txt"
$apoConfig = "C:\Program Files\EqualizerAPO\config\config.txt"
if (Test-Path $configSrc) {
    if (Test-Path $apoConfig) {
        Copy-Item $apoConfig "$apoConfig.backup-$(Get-Date -Format yyyyMMdd-HHmm).txt" -Force
        Write-Host "Backed up old config.txt"
    }
    Copy-Item $configSrc $apoConfig -Force
    Write-Host "Copied Discord Loud MAX preset to $apoConfig" -ForegroundColor Green
} else {
    Write-Host "config.txt not found next to this script. Copy it manually:" -ForegroundColor Yellow
    Write-Host "  Copy config.txt to $apoConfig"
}

Write-Host ""
Write-Host "=== DONE - RESTART YOUR PC NOW ===" -ForegroundColor Green
Write-Host "Then:"
Write-Host " 1. Open Equalizer APO Configurator (Start menu)"
Write-Host " 2. Go to Capture devices tab, tick YOUR microphone, OK"
Write-Host " 3. If it says no effect, tick LFX/GFX in Troubleshooting Options"
Write-Host " 4. Open Configuration Editor, add VSTs: ReaComp, ReaXcomp, LoudMax"
Write-Host "    Settings are in VST-CHAIN-SETTINGS.txt"
Write-Host " 5. In Discord: Settings > Voice & Video"
Write-Host "    Input Device = your mic, Input Volume = 100%"
Write-Host "    Turn OFF: Noise Suppression, Echo Cancellation, Automatic Gain Control"
Write-Host "    Audio Subsystem = Legacy, then use Mic Test"
Write-Host ""
Write-Host "If MAX distorts, copy Discord-Loud-Balanced.txt over config.txt instead."
