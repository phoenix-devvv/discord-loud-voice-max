@echo off
REM v7 STREAMER LOW-LATENCY - run as Administrator
REM Does NOT reinstall Equalizer APO if already installed
powershell -ExecutionPolicy Bypass -File "%~dp0INSTALL-V7-STREAMER.ps1"
pause
