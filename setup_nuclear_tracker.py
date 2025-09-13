"""
Setup script for Nuclear Investment Tracker
Installs dependencies and initializes the system
"""

import os
import subprocess
import sys
from pathlib import Path


def install_requirements():
    """Install required packages"""
    requirements = [
        "yfinance>=0.2.0",
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "schedule>=1.2.0",
        "sqlite3",  # Usually built-in
        "typing_extensions"
    ]

    print("Installing required packages...")
    for package in requirements:
        if package == "sqlite3":
            continue  # Built into Python
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✓ {package} installed")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")


def setup_environment_variables():
    """Guide user through setting up environment variables"""
    print("\n" + "="*60)
    print("ENVIRONMENT VARIABLES SETUP")
    print("="*60)

    print("\nTo use the Nuclear Investment Tracker, you need to set up Gmail credentials.")
    print("Follow these steps:")

    print("\n1. Enable 2-Factor Authentication on your Gmail account")
    print("2. Generate an App Password:")
    print("   - Go to Google Account settings")
    print("   - Security > App passwords")
    print("   - Generate password for 'Mail'")

    print("\n3. Set environment variables (Windows):")
    print("   setx GMAIL_EMAIL \"your-email@gmail.com\"")
    print("   setx GMAIL_APP_PASSWORD \"your-16-digit-app-password\"")

    print("\n4. Or add to your system permanently:")
    print("   - Search 'Environment Variables' in Windows")
    print("   - Add the variables to User or System variables")

    print("\n5. Restart your command prompt/terminal after setting variables")


def create_batch_files():
    """Create convenient batch files for running the system"""

    # Start scheduler batch file
    start_batch = """@echo off
echo Starting Nuclear Investment Tracker Scheduler...
python nuclear_scheduler.py --start
pause
"""

    with open("start_nuclear_tracker.bat", "w") as f:
        f.write(start_batch)

    # Test report batch file
    test_batch = """@echo off
echo Running Nuclear Investment Test Report...
python nuclear_scheduler.py --test
pause
"""

    with open("test_nuclear_report.bat", "w") as f:
        f.write(test_batch)

    # Status check batch file
    status_batch = """@echo off
echo Nuclear Investment Tracker Status...
python nuclear_scheduler.py --status
pause
"""

    with open("check_nuclear_status.bat", "w") as f:
        f.write(status_batch)

    print("✓ Created batch files:")
    print("  - start_nuclear_tracker.bat")
    print("  - test_nuclear_report.bat")
    print("  - check_nuclear_status.bat")


def test_system():
    """Test if the system is properly configured"""
    print("\n" + "="*60)
    print("SYSTEM TEST")
    print("="*60)

    # Test imports
    print("\nTesting imports...")
    try:
        import yfinance as yf
        print("✓ yfinance")

        import pandas as pd
        print("✓ pandas")

        import schedule
        print("✓ schedule")

        import sqlite3
        print("✓ sqlite3")

        import smtplib
        print("✓ smtplib")

    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

    # Test environment variables
    print("\nTesting environment variables...")
    email = os.getenv('GMAIL_EMAIL')
    password = os.getenv('GMAIL_APP_PASSWORD')

    if email and password:
        print("✓ Gmail credentials found")
        if "@gmail.com" in email:
            print("✓ Email format looks correct")
        else:
            print("⚠ Email should be a Gmail address")

        if len(password) == 16:
            print("✓ App password length correct")
        else:
            print("⚠ App password should be 16 characters")
    else:
        print("✗ Gmail credentials not found")
        print("Please set GMAIL_EMAIL and GMAIL_APP_PASSWORD environment variables")
        return False

    # Test database creation
    print("\nTesting database creation...")
    try:
        from nuclear_weekly_analyzer import NuclearValuationAnalyzer
        analyzer = NuclearValuationAnalyzer()
        print("✓ Database initialized successfully")
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False

    print("\n✓ All tests passed! System is ready to use.")
    return True


def main():
    """Main setup function"""
    print("="*60)
    print("NUCLEAR INVESTMENT TRACKER SETUP")
    print("="*60)

    print(f"Setting up in: {os.getcwd()}")

    # Install requirements
    install_requirements()

    # Create batch files
    create_batch_files()

    # Setup environment variables guide
    setup_environment_variables()

    # Test system
    if not test_system():
        print("\n⚠ Setup incomplete. Please fix the issues above and run again.")
        return

    print("\n" + "="*60)
    print("SETUP COMPLETE!")
    print("="*60)

    print("\nQuick Start Guide:")
    print("1. Set your Gmail credentials (see instructions above)")
    print("2. Restart your terminal")
    print("3. Run test report: python nuclear_scheduler.py --test")
    print("4. Start scheduler: python nuclear_scheduler.py --start")
    print("\nOr use the batch files:")
    print("- test_nuclear_report.bat (run test)")
    print("- start_nuclear_tracker.bat (start scheduler)")
    print("- check_nuclear_status.bat (check status)")

    print("\nSchedule:")
    print("- Weekly reports: Every Sunday at 8:00 AM")
    print("- Monthly summaries: First Sunday of month at 9:00 AM")
    print("- Health checks: Daily at 7:00 AM")

    print("\nRecipients:")
    print("- rrgu26@gmail.com")
    print("- alexosberg@gmail.com")

    print("\nFiles created:")
    files = [
        "nuclear_weekly_analyzer.py",
        "nuclear_email_reporter.py",
        "nuclear_scheduler.py",
        "start_nuclear_tracker.bat",
        "test_nuclear_report.bat",
        "check_nuclear_status.bat"
    ]

    for file in files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} (missing)")


if __name__ == "__main__":
    main()