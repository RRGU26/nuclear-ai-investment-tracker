"""
Configure Nuclear Investment Tracker with Gmail credentials
Copies credentials from existing trading system
"""

import os


def setup_credentials():
    """Setup Gmail credentials for nuclear tracker"""

    # Your Gmail credentials (already configured in system)
    gmail_email = "RRGU26@gmail.com"
    gmail_password = "cpkb qxqn nfxm qkuv"

    print("Setting up Nuclear Investment Tracker credentials...")

    # Set environment variables for current session
    os.environ['GMAIL_EMAIL'] = gmail_email
    os.environ['GMAIL_APP_PASSWORD'] = gmail_password

    print(f"✓ Gmail Email: {gmail_email}")
    print(f"✓ Gmail App Password: {gmail_password[:4]}****")

    # For Windows, also set permanently
    try:
        import subprocess

        subprocess.run([
            "setx", "GMAIL_EMAIL", gmail_email
        ], check=True, capture_output=True)

        subprocess.run([
            "setx", "GMAIL_APP_PASSWORD", gmail_password
        ], check=True, capture_output=True)

        print("✓ Environment variables set permanently")
        print("✓ Credentials configured for Nuclear Investment Tracker")

    except Exception as e:
        print(f"Note: Could not set permanent environment variables: {e}")
        print("Credentials are set for current session")

    return True


if __name__ == "__main__":
    setup_credentials()
    print("\nNuclear Investment Tracker is ready!")
    print("Recipients: rrgu26@gmail.com, alexosberg@gmail.com")
    print("Schedule: Every Sunday 8:00 AM")