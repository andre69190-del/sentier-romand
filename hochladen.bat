@echo off
REM Sentier Romand - neue Version von Hand zu GitHub hochladen (danach veroeffentlicht Coolify automatisch)
cd /d "%~dp0"
set /p REL=<RELEASE.txt
echo Speichere Version: %REL%
git add -A
git commit -m "Sentier Romand %REL%"
echo.
echo Lade zu GitHub hoch ...
git push
if errorlevel 1 (echo. & echo Hochladen hat nicht geklappt - bitte Meldung oben an Claude schicken.) else (echo. & echo Fertig. In ca. 1-2 Minuten ist https://sentier.arndt-software.de aktuell.)
echo.
pause
