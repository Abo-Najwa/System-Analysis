@echo off
title System Analysis Tool v0.1.0 - by xsayfex
color 0A

:start
cls
echo.
echo ================================================================
echo            SYSTEM ANALYSIS TOOL v0.1.0
echo                  Created by: xsayfex
echo ================================================================
echo.
echo Choose your interface:
echo.
echo   [1] GUI Version (Graphical Interface) - Recommended
echo   [2] CLI Version (Command Line Interface)
echo   [3] View Credits
echo   [4] Exit
echo.
echo ================================================================
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto gui
if "%choice%"=="2" goto cli
if "%choice%"=="3" goto credits
if "%choice%"=="4" goto exit
goto invalid

:gui
cls
echo.
echo ================================================================
echo                  Starting GUI Version...
echo                  System Analysis Tool v0.1.0
echo                     by xsayfex
echo ================================================================
echo.
python main_gui.py
goto end

:cli
cls
echo.
echo ================================================================
echo                  Starting CLI Version...
echo                  System Analysis Tool v0.1.0
echo                     by xsayfex
echo ================================================================
echo.
python main.py
goto end

:credits
cls
echo.
type CREDITS.txt
echo.
echo.
echo Press any key to return to menu...
pause >nul
goto start

:invalid
cls
echo.
echo ================================================================
echo                      INVALID CHOICE
echo              Please enter a number between 1-4
echo ================================================================
timeout /t 2 >nul
goto start

:exit
cls
echo.
echo ================================================================
echo              System Analysis Tool v0.1.0
echo                   Created by: xsayfex
echo                  Thank you for using!
echo ================================================================
echo.
timeout /t 2 >nul
exit

:end
echo.
echo.
echo ================================================================
echo              System Analysis Tool v0.1.0
echo                   Created by: xsayfex
echo ================================================================
echo.
echo Press any key to return to menu...
pause >nul
goto start
