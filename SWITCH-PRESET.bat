@echo off
REM Switch Discord mic preset (1-14, plus 0 to restore backup) - run as Administrator
REM Does NOT reinstall Equalizer APO
powershell -ExecutionPolicy Bypass -File "%~dp0SWITCH-PRESET.ps1"
pause
