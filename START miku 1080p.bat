@echo off
rem Double-click this (keep it next to miku_1080p.pyw). It installs what the macro
rem needs the first time, checks it works, then starts it. A black window with
rem text is normal - read it if something goes wrong.
cd /d "%~dp0"
title Miku macro 1080p - setup

set "PY="
py -3 -c "import sys" >nul 2>&1 && set "PY=py -3"
if not defined PY python -c "import sys" >nul 2>&1 && set "PY=python"
if not defined PY (
    echo.
    echo  Python is not installed.
    echo  Get it from https://www.python.org/downloads/  and in the installer TICK
    echo  "Add python.exe to PATH" ^(bottom of the first screen^), then run this again.
    echo.
    pause
    exit /b 1
)
echo Using: %PY%
%PY% --version

%PY% -c "import numpy, dxcam, tkinter" >nul 2>&1
if errorlevel 1 (
    echo.
    echo Installing numpy + dxcam ^(first time only, takes a minute^)...
    %PY% -m pip install --user --upgrade numpy dxcam
    %PY% -c "import numpy, dxcam, tkinter" >nul 2>&1
    if errorlevel 1 (
        echo.
        echo  Install FAILED - send a screenshot of this window.
        %PY% -c "import numpy, dxcam, tkinter"
        pause
        exit /b 1
    )
)

echo.
echo Checking the macro...
%PY% miku_1080p.pyw --selftest
if errorlevel 1 (
    echo.
    echo  Self-test FAILED - send a screenshot of this window.
    pause
    exit /b 1
)
if /i "%~1"=="test" exit /b 0

echo.
echo Starting the macro. Nothing pops up: go into Roblox - a small label shows
echo up there. To close it: Ctrl+End, or right-click the round teal icon by the
echo clock -^> Exit. Problems get written to miku_errors_1080p.log.
if "%PY%"=="py -3" (start "" pyw -3 miku_1080p.pyw) else (start "" pythonw miku_1080p.pyw)
timeout /t 8
