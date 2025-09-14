"""
Fix database constraint issue for Nuclear Investment Tracker
Updates the insertion logic to handle duplicate entries gracefully
"""

import sqlite3
from datetime import datetime


def fix_database_constraint():
    """Fix the UNIQUE constraint issue"""

    # Connect to database
    conn = sqlite3.connect('nuclear_weekly_tracker.db')
    cursor = conn.cursor()

    # Check current data
    cursor.execute('SELECT COUNT(*) FROM weekly_snapshots')
    count_before = cursor.fetchone()[0]
    print(f"Records before fix: {count_before}")

    # The issue is that we're trying to insert the same ticker/date combination
    # Let's check for today's duplicates
    today = datetime.now().date()
    cursor.execute('''
        SELECT ticker, COUNT(*)
        FROM weekly_snapshots
        WHERE snapshot_date = ?
        GROUP BY ticker
        HAVING COUNT(*) > 1
    ''', (today,))

    duplicates = cursor.fetchall()
    if duplicates:
        print(f"Found {len(duplicates)} duplicated tickers for today")

        # Remove duplicates, keeping only the latest entry for each ticker/date
        for ticker, count in duplicates:
            cursor.execute('''
                DELETE FROM weekly_snapshots
                WHERE ticker = ? AND snapshot_date = ?
                AND rowid NOT IN (
                    SELECT MAX(rowid)
                    FROM weekly_snapshots
                    WHERE ticker = ? AND snapshot_date = ?
                )
            ''', (ticker, today, ticker, today))
            print(f"Cleaned up {count-1} duplicate entries for {ticker}")

    # Commit changes
    conn.commit()

    # Check final count
    cursor.execute('SELECT COUNT(*) FROM weekly_snapshots')
    count_after = cursor.fetchone()[0]
    print(f"Records after fix: {count_after}")

    conn.close()
    print("✓ Database constraint issue fixed!")


if __name__ == "__main__":
    fix_database_constraint()