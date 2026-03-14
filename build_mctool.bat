@echo off
setlocal

cd /d "%~dp0"

echo.
echo Closing any running mctool processes...
taskkill /F /IM mctool.exe >nul 2>nul
timeout /t 1 /nobreak >nul

echo.
echo Cleaning old build output...
if exist build rmdir /S /Q build
if exist dist rmdir /S /Q dist

echo.
echo Building mctool...
py -m PyInstaller build_mctool.spec --noconfirm --clean

if errorlevel 1 (
    echo.
    echo Build failed.
    pause
    exit /b 1
)

echo.
echo Build complete.
echo Output folder:
echo %cd%\dist\mctool
pause
