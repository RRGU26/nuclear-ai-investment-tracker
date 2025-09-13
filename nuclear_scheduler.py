"""
Nuclear Investment Automated Scheduler
Runs weekly nuclear investment analysis and sends email reports
"""

import schedule
import time
import os
import logging
from datetime import datetime, timedelta
from nuclear_email_reporter import NuclearEmailReporter
import sqlite3
import threading
import json


class NuclearInvestmentScheduler:
    """Automated scheduler for nuclear investment reports"""

    def __init__(self):
        self.setup_logging()
        self.reporter = NuclearEmailReporter()
        self.is_running = False
        self.scheduler_thread = None

        # Email configuration
        self.sender_email = os.getenv("GMAIL_EMAIL")
        self.sender_password = os.getenv("GMAIL_APP_PASSWORD")
        self.recipients = ["rrgu26@gmail.com", "alexosberg@gmail.com"]

        # Verify configuration
        self.verify_configuration()

    def setup_logging(self):
        """Setup logging for scheduler"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('nuclear_scheduler.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def verify_configuration(self):
        """Verify email configuration"""
        if not self.sender_email or not self.sender_password:
            self.logger.error("Gmail credentials not found. Please set GMAIL_EMAIL and GMAIL_APP_PASSWORD environment variables")
            return False

        if self.sender_email == "your-email@gmail.com":
            self.logger.error("Please configure actual Gmail credentials")
            return False

        self.logger.info("Email configuration verified")
        return True

    def send_weekly_report(self):
        """Send weekly nuclear investment report"""
        try:
            self.logger.info("Starting weekly nuclear investment analysis...")

            # Send the report
            success = self.reporter.send_weekly_report(
                self.sender_email,
                self.sender_password,
                self.recipients
            )

            if success:
                self.logger.info("Weekly nuclear investment report sent successfully")
                self.log_report_sent()
            else:
                self.logger.error("Failed to send weekly nuclear investment report")

        except Exception as e:
            self.logger.error(f"Error in weekly report generation: {e}")
            self.send_error_notification(str(e))

    def send_monthly_summary(self):
        """Send monthly performance summary"""
        try:
            self.logger.info("Generating monthly nuclear investment summary...")

            # Get monthly data from database
            monthly_data = self.get_monthly_performance()

            if monthly_data:
                # Generate and send monthly report
                # This could be expanded with more detailed monthly analysis
                self.logger.info("Monthly summary would be sent here")
            else:
                self.logger.warning("No monthly data available")

        except Exception as e:
            self.logger.error(f"Error in monthly summary: {e}")

    def get_monthly_performance(self) -> dict:
        """Get monthly performance data"""
        try:
            conn = sqlite3.connect(self.reporter.analyzer.db_path)

            # Get data from last 30 days
            thirty_days_ago = (datetime.now() - timedelta(days=30)).date()

            query = '''
                SELECT ticker, price, valuation_score, ytd_return, pe_ratio
                FROM weekly_snapshots
                WHERE snapshot_date >= ?
                ORDER BY snapshot_date DESC
            '''

            import pandas as pd
            df = pd.read_sql_query(query, conn, params=(thirty_days_ago,))
            conn.close()

            if df.empty:
                return {}

            # Calculate monthly stats
            monthly_stats = {
                'period': f"{thirty_days_ago} to {datetime.now().date()}",
                'avg_monthly_return': df['ytd_return'].mean() * 100,
                'best_performer': df.loc[df['ytd_return'].idxmax()]['ticker'] if len(df) > 0 else None,
                'worst_performer': df.loc[df['ytd_return'].idxmin()]['ticker'] if len(df) > 0 else None,
                'avg_valuation_score': df['valuation_score'].mean(),
                'stocks_tracked': df['ticker'].nunique()
            }

            return monthly_stats

        except Exception as e:
            self.logger.error(f"Error getting monthly performance: {e}")
            return {}

    def send_error_notification(self, error_msg: str):
        """Send error notification email"""
        try:
            import smtplib
            import ssl
            from email.mime.text import MIMEText

            subject = "Nuclear Investment Tracker - Error Alert"
            body = f"""
            Nuclear Investment Tracker Error

            Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            Error: {error_msg}

            Please check the system logs for more details.
            """

            message = MIMEText(body)
            message["Subject"] = subject
            message["From"] = self.sender_email
            message["To"] = ", ".join(self.recipients)

            context = ssl.create_default_context()
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, self.recipients, message.as_string())

            self.logger.info("Error notification sent")

        except Exception as e:
            self.logger.error(f"Failed to send error notification: {e}")

    def log_report_sent(self):
        """Log successful report sending to database"""
        try:
            conn = sqlite3.connect(self.reporter.analyzer.db_path)
            cursor = conn.cursor()

            # Create reports log table if it doesn't exist
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS report_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    report_date DATE,
                    report_type TEXT,
                    status TEXT,
                    recipients TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            cursor.execute('''
                INSERT INTO report_log (report_date, report_type, status, recipients)
                VALUES (?, ?, ?, ?)
            ''', (datetime.now().date(), 'weekly', 'sent', ','.join(self.recipients)))

            conn.commit()
            conn.close()

        except Exception as e:
            self.logger.error(f"Failed to log report: {e}")

    def setup_schedule(self):
        """Setup automated schedule"""
        # Weekly report every Sunday at 8:00 AM
        schedule.every().sunday.at("08:00").do(self.send_weekly_report)

        # Monthly summary on the first Sunday of each month at 9:00 AM
        schedule.every().sunday.at("09:00").do(self.check_monthly_summary)

        # Health check every day at 7:00 AM
        schedule.every().day.at("07:00").do(self.health_check)

        self.logger.info("Schedule configured:")
        self.logger.info("- Weekly reports: Sunday 8:00 AM")
        self.logger.info("- Monthly summaries: First Sunday 9:00 AM")
        self.logger.info("- Health checks: Daily 7:00 AM")

    def check_monthly_summary(self):
        """Check if this is the first Sunday of the month"""
        now = datetime.now()
        first_day = now.replace(day=1)
        first_sunday = first_day + timedelta(days=(6 - first_day.weekday()) % 7)

        # Check if today is within 7 days of the first Sunday
        if abs((now.date() - first_sunday.date()).days) <= 7:
            self.send_monthly_summary()

    def health_check(self):
        """Perform daily health check"""
        try:
            # Check database connectivity
            conn = sqlite3.connect(self.reporter.analyzer.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM weekly_snapshots")
            count = cursor.fetchone()[0]
            conn.close()

            # Check if we have recent data
            if count == 0:
                self.logger.warning("No data in weekly_snapshots table")
            else:
                self.logger.info(f"Health check passed: {count} records in database")

        except Exception as e:
            self.logger.error(f"Health check failed: {e}")

    def start_scheduler(self):
        """Start the scheduler in a separate thread"""
        if self.is_running:
            self.logger.warning("Scheduler is already running")
            return

        if not self.verify_configuration():
            self.logger.error("Cannot start scheduler: configuration invalid")
            return

        self.setup_schedule()
        self.is_running = True

        def run_scheduler():
            self.logger.info("Nuclear Investment Scheduler started")
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute

        self.scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        self.scheduler_thread.start()

        self.logger.info("Scheduler started successfully")

    def stop_scheduler(self):
        """Stop the scheduler"""
        if not self.is_running:
            self.logger.warning("Scheduler is not running")
            return

        self.is_running = False
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=5)

        schedule.clear()
        self.logger.info("Scheduler stopped")

    def run_test_report(self):
        """Run a test report immediately"""
        self.logger.info("Running test nuclear investment report...")
        self.send_weekly_report()

    def get_next_run_times(self):
        """Get next scheduled run times"""
        jobs = schedule.get_jobs()
        if not jobs:
            return []

        next_runs = []
        for job in jobs:
            next_runs.append({
                'job': str(job.job_func.__name__),
                'next_run': job.next_run.strftime('%Y-%m-%d %H:%M:%S') if job.next_run else 'Not scheduled'
            })

        return next_runs

    def get_status(self):
        """Get scheduler status"""
        return {
            'is_running': self.is_running,
            'email_configured': bool(self.sender_email and self.sender_password),
            'recipients': self.recipients,
            'next_runs': self.get_next_run_times(),
            'log_file': 'nuclear_scheduler.log'
        }


def main():
    """Main function for command line usage"""
    import argparse

    parser = argparse.ArgumentParser(description='Nuclear Investment Scheduler')
    parser.add_argument('--start', action='store_true', help='Start the scheduler')
    parser.add_argument('--test', action='store_true', help='Run test report')
    parser.add_argument('--status', action='store_true', help='Show status')

    args = parser.parse_args()

    scheduler = NuclearInvestmentScheduler()

    if args.test:
        scheduler.run_test_report()
    elif args.status:
        status = scheduler.get_status()
        print("Nuclear Investment Scheduler Status:")
        print(f"Running: {status['is_running']}")
        print(f"Email Configured: {status['email_configured']}")
        print(f"Recipients: {', '.join(status['recipients'])}")
        print("\nNext Scheduled Runs:")
        for run in status['next_runs']:
            print(f"  {run['job']}: {run['next_run']}")
    elif args.start:
        scheduler.start_scheduler()
        try:
            # Keep the main thread alive
            while scheduler.is_running:
                time.sleep(60)
        except KeyboardInterrupt:
            print("\nStopping scheduler...")
            scheduler.stop_scheduler()
    else:
        print("Use --start, --test, or --status")


if __name__ == "__main__":
    main()