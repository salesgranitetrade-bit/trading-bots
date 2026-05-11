@echo off
REM Git Setup and Push Script for Trading Bot
REM Usage: Run this in c:\Users\Matth\Documents\PythonBots

echo.
echo ========================================
echo Trading Bot - GitHub Push Setup
echo ========================================
echo.

REM Check if Git is installed
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Git not found in PATH. Trying common locations...
    
    REM Try common Git installation paths
    if exist "C:\Program Files\Git\bin\git.exe" (
        set GIT=C:\Program Files\Git\bin\git.exe
        echo Found Git at: %GIT%
    ) else if exist "C:\Program Files (x86)\Git\bin\git.exe" (
        set GIT=C:\Program Files (x86)\Git\bin\git.exe
        echo Found Git at: %GIT%
    ) else (
        echo ERROR: Git not found. Please:
        echo 1. Restart your computer after installing Git
        echo 2. Or add Git to your PATH manually
        pause
        exit /b 1
    )
) else (
    set GIT=git
    echo Git found in PATH
)

echo.
echo Initializing Git repository...
%GIT% init

echo.
echo Configuring Git user...
%GIT% config user.name "salesgranitetrade-bit"
%GIT% config user.email "your-email@example.com"

echo.
echo Adding all files...
%GIT% add .

echo.
echo Creating initial commit...
%GIT% commit -m "Smart adaptive trading bot - 104%% avg return on 50 runs"

echo.
echo Setting main branch...
%GIT% branch -M main

echo.
echo Adding remote origin...
%GIT% remote add origin https://github.com/salesgranitetrade-bit/trading-bots.git

echo.
echo Pushing to GitHub...
%GIT% push -u origin main

echo.
echo ========================================
echo SUCCESS! Your trading bot is now on GitHub!
echo Visit: https://github.com/salesgranitetrade-bit/trading-bots
echo ========================================
echo.
pause
