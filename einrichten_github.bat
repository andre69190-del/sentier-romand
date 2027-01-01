@echo off
REM Sentier Romand - EINMALIG: Git-Repo anlegen, zu GitHub hochladen und automatisches Hochladen einrichten.
REM Voraussetzung: Auf GitHub gibt es das LEERE Repo andre69190-del/sentier-romand (ohne README).
REM Andere Projekte (PolskiSzlak, EnglishTrail) werden NICHT angefasst.
cd /d "%~dp0"
echo.
echo === Sentier Romand: GitHub einrichten ===
where git >nul 2>&1 || (echo Git ist nicht installiert. Bitte Claude Bescheid geben. & pause & exit /b 1)
if not exist ".git" (
  git init -b main
  git remote add origin https://github.com/andre69190-del/sentier-romand.git
)
git config user.name >nul 2>&1 || git config user.name "Andre Arndt"
git config user.email >nul 2>&1 || git config user.email "farndt691@gmail.com"
set /p REL=<RELEASE.txt
git add -A
git commit -m "Sentier Romand %REL%" >nul 2>&1
git push -u origin main
if errorlevel 1 (echo. & echo Hochladen hat nicht geklappt - bitte die Meldung oben an Claude schicken. & pause & exit /b 1)
echo.
echo === Automatisches Hochladen alle 10 Minuten einrichten ===
schtasks /create /tn "Sentier Romand Auto-Upload" /sc minute /mo 10 /tr "wscript.exe \"%~dp0auto_hochladen.vbs\"" /f
if errorlevel 1 (echo Aufgabe konnte nicht angelegt werden - bitte Claude Bescheid geben.) else (echo Fertig. Neue Versionen werden ab jetzt automatisch zu GitHub hochgeladen.)
echo.
pause
