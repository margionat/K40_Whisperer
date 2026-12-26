@echo off
rem ---------------------------------------------------------------------
rem Build Windows executable for K40 Whisperer (Python 3 + PyInstaller)
rem ---------------------------------------------------------------------
if exist build rmdir /S /Q build
if exist dist rmdir /S /Q dist
if exist k40_whisperer.spec del /Q k40_whisperer.spec

py -m PyInstaller ^
    --noconsole ^
    --onefile ^
    --icon=scorchworks.ico ^
    --name=k40_whisperer ^
    --hidden-import=lxml.etree ^
    --hidden-import=lxml._elementpath ^
    k40_whisperer.py

if errorlevel 1 (
    echo.
    echo Build failed! Make sure dependencies and PyInstaller are installed:
    echo   py -m pip install -r requirements.txt pyinstaller
    pause
    exit /b 1
)

if exist build rmdir /S /Q build
if exist k40_whisperer.spec del /Q k40_whisperer.spec

echo.
echo Build completed: dist\k40_whisperer.exe
pause
