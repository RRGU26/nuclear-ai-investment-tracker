@echo off
echo ================================================================
echo NUCLEAR AI INVESTMENT TRACKER - STARTING SCHEDULER
echo ================================================================
echo.
echo This will start the automated weekly nuclear investment reports
echo Sent to: rrgu26@gmail.com and alexosberg@gmail.com
echo Schedule: Every Sunday at 8:00 AM
echo.
echo Press Ctrl+C to stop the scheduler
echo ================================================================
echo.

cd /d "%~dp0"
python nuclear_scheduler.py --start