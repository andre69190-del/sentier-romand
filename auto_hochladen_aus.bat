@echo off
REM Automatisches Hochladen von Sentier Romand wieder abschalten
schtasks /delete /tn "Sentier Romand Auto-Upload" /f
pause
