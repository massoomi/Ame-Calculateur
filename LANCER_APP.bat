@echo off
title Calculateur d'Echangeurs
echo =================================================
echo        CALCULATEUR D'ECHANGEURS - EVAMEC
echo =================================================
echo.
echo Verification du systeme...

REM Aller dans le dossier du script
cd /d "%~dp0"

REM Tuer tous les processus Python existants de ce dossier
echo Nettoyage des processus precedents...
taskkill /f /im python.exe >nul 2>&1

REM Attendre 2 secondes
timeout /t 2 >nul

REM Vérifications de base
if not exist "python-portable\python.exe" (
    echo ERREUR : Python portable non trouve !
    echo Verifiez que le dossier python-portable existe.
    pause
    exit /b 1
)

if not exist "app.py" (
    echo ERREUR : app.py non trouve !
    echo Verifiez que le fichier app.py est present.
    pause
    exit /b 1
)

echo Python portable detecte - OK
echo Fichier app.py detecte - OK

REM Créer un fichier lock pour éviter les lancements multiples
if exist "app.lock" (
    echo ATTENTION : Fichier de verrou detecte !
    echo Suppression du verrou precedent...
    del app.lock 2>nul
    timeout /t 2 >nul
)

echo. > app.lock

REM Recherche d'un port disponible
echo Recherche d'un port disponible...
set /a port=8501
:tryport
netstat -an 2>nul | find ":%port% " >nul
if %errorlevel% equ 0 (
    echo Port %port% occupe, essai du port suivant...
    set /a port+=1
    if %port% lss 8520 goto tryport
    echo Tous les ports sont occupes !
    echo Fermez vos navigateurs et autres applications, puis reessayez.
    del app.lock
    pause
    exit /b 1
)

echo Port %port% disponible - OK
echo.
echo =================================================
echo   LANCEMENT DE L'APPLICATION SUR LE PORT %port%
echo =================================================
echo.
echo IMPORTANT : 
echo 1. Allez sur : http://localhost:%port%
echo 2. Gardez cette fenetre ouverte pendant l'utilisation
echo 3. Pour arreter : fermez cette fenetre ou appuyez Ctrl+C
echo.
echo Lancement en cours...
echo.

REM Lancer Streamlit
python-portable\python.exe -m streamlit run app.py --server.headless true --server.port %port% --browser.gatherUsageStats false --server.address localhost

REM Nettoyage à la fermeture
echo.
echo Nettoyage en cours...
del app.lock 2>nul
taskkill /f /im python.exe >nul 2>&1

echo Application fermee proprement.
echo Appuyez sur une touche pour quitter.
pause