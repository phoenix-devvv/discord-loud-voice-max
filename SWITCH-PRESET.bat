@echo off
REM Switch Discord mic preset - run as Administrator
REM Does NOT reinstall Equalizer APO
powershell -ExecutionPolicy Bypass -File "%~dp0SWITCH-PRESET.ps1"
pause
