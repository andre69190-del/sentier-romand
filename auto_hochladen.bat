@echo off
REM Sentier Romand - wird alle 10 Minuten unsichtbar von der Windows-Aufgabenplanung gestartet.
REM Laedt NUR hoch, wenn eine neue, gepruefte Version freigegeben ist (RELEASE.txt geaendert).
REM Danach baut Coolify sentier.arndt-software.de automatisch neu.
cd /d "%~dp0"
if not exist ".git" exit /b 0
git diff --quiet HEAD -- RELEASE.txt 2>nul && git ls-files --error-unmatch RELEASE.txt >nul 2>&1 && exit /b 0
set /p REL=<RELEASE.txt
git add -A
git commit -m "Sentier Romand %REL%" >nul 2>&1
git push >> "%~dp0auto_hochladen.log" 2>&1
exit /b 0
