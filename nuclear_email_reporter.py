"""
Nuclear Investment Email Reporter
Sends comprehensive weekly reports with valuation analysis and market developments
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
import sqlite3
import pandas as pd
from typing import Dict, List, Any
import os
from nuclear_weekly_analyzer import NuclearValuationAnalyzer


class NuclearEmailReporter:
    """Generate and send nuclear investment email reports"""

    def __init__(self):
        self.analyzer = NuclearValuationAnalyzer()
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587

    def generate_html_report(self, weekly_data: Dict) -> str:
        """Generate comprehensive HTML email report"""

        # Get recommendations
        recommendations = weekly_data.get('recommendations', [])
        developments = weekly_data.get('top_developments', [])
        summary = weekly_data.get('market_summary', {})

        # Separate recommendations by action
        buy_recs = [r for r in recommendations if r.get('action') == 'BUY']
        watch_recs = [r for r in recommendations if r.get('action') == 'WATCH']

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Nuclear AI Investment Weekly Report</title>
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    border-radius: 10px 10px 0 0;
                    text-align: center;
                }}
                .header h1 {{
                    margin: 0;
                    font-size: 28px;
                    font-weight: 700;
                }}
                .header .subtitle {{
                    margin-top: 10px;
                    font-size: 16px;
                    opacity: 0.95;
                }}
                .container {{
                    background: white;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }}
                .section {{
                    margin-bottom: 30px;
                }}
                .section-title {{
                    color: #667eea;
                    font-size: 20px;
                    font-weight: 600;
                    margin-bottom: 15px;
                    padding-bottom: 10px;
                    border-bottom: 2px solid #f0f0f0;
                }}
                .metric-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 15px;
                    margin: 20px 0;
                }}
                .metric-card {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 8px;
                    border-left: 4px solid #667eea;
                }}
                .metric-label {{
                    color: #6c757d;
                    font-size: 12px;
                    text-transform: uppercase;
                    margin-bottom: 5px;
                }}
                .metric-value {{
                    font-size: 24px;
                    font-weight: 600;
                    color: #333;
                }}
                .recommendation-card {{
                    background: #fff;
                    border: 1px solid #e0e0e0;
                    border-radius: 8px;
                    padding: 20px;
                    margin-bottom: 15px;
                    transition: all 0.3s ease;
                }}
                .recommendation-card:hover {{
                    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                }}
                .buy-signal {{
                    border-left: 4px solid #28a745;
                }}
                .watch-signal {{
                    border-left: 4px solid #ffc107;
                }}
                .stock-header {{
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    margin-bottom: 10px;
                }}
                .stock-ticker {{
                    font-size: 18px;
                    font-weight: 700;
                    color: #333;
                }}
                .stock-name {{
                    color: #6c757d;
                    font-size: 14px;
                }}
                .action-badge {{
                    padding: 4px 12px;
                    border-radius: 20px;
                    font-size: 12px;
                    font-weight: 600;
                    text-transform: uppercase;
                }}
                .buy-badge {{
                    background: #d4edda;
                    color: #155724;
                }}
                .watch-badge {{
                    background: #fff3cd;
                    color: #856404;
                }}
                .valuation-table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin: 15px 0;
                }}
                .valuation-table th {{
                    background: #f8f9fa;
                    padding: 10px;
                    text-align: left;
                    font-weight: 600;
                    color: #495057;
                    border-bottom: 2px solid #dee2e6;
                }}
                .valuation-table td {{
                    padding: 10px;
                    border-bottom: 1px solid #dee2e6;
                }}
                .positive {{
                    color: #28a745;
                    font-weight: 600;
                }}
                .negative {{
                    color: #dc3545;
                    font-weight: 600;
                }}
                .neutral {{
                    color: #6c757d;
                }}
                .development-item {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 8px;
                    margin-bottom: 10px;
                    border-left: 4px solid #17a2b8;
                }}
                .development-headline {{
                    font-weight: 600;
                    color: #333;
                    margin-bottom: 5px;
                }}
                .development-details {{
                    color: #6c757d;
                    font-size: 14px;
                }}
                .risk-badge {{
                    display: inline-block;
                    padding: 2px 8px;
                    border-radius: 12px;
                    font-size: 11px;
                    font-weight: 600;
                    margin-left: 10px;
                }}
                .risk-low {{
                    background: #d4edda;
                    color: #155724;
                }}
                .risk-medium {{
                    background: #fff3cd;
                    color: #856404;
                }}
                .risk-high {{
                    background: #f8d7da;
                    color: #721c24;
                }}
                .footer {{
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #f0f0f0;
                    text-align: center;
                    color: #6c757d;
                    font-size: 14px;
                }}
                .disclaimer {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 8px;
                    margin-top: 20px;
                    font-size: 12px;
                    color: #6c757d;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>⚛️ Nuclear AI Investment Weekly Report</h1>
                <div class="subtitle">
                    {datetime.now().strftime('%B %d, %Y')} | Tracking AI-Driven Nuclear Renaissance
                </div>
            </div>

            <div class="container">
                <!-- Market Summary -->
                <div class="section">
                    <h2 class="section-title">📊 Market Overview</h2>
                    <div class="metric-grid">
                        <div class="metric-card">
                            <div class="metric-label">Avg Weekly Return</div>
                            <div class="metric-value {self.get_color_class(summary.get('avg_weekly_return', 0))}">
                                {summary.get('avg_weekly_return', 0):.2f}%
                            </div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-label">Avg YTD Return</div>
                            <div class="metric-value {self.get_color_class(summary.get('avg_ytd_return', 0))}">
                                {summary.get('avg_ytd_return', 0):.2f}%
                            </div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-label">Avg Valuation Score</div>
                            <div class="metric-value">
                                {summary.get('avg_valuation_score', 0):.1f}/100
                            </div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-label">Market Sentiment</div>
                            <div class="metric-value">
                                {summary.get('bullish_count', 0)} 🟢 / {summary.get('bearish_count', 0)} 🔴
                            </div>
                        </div>
                    </div>

                    <p style="margin-top: 15px;">
                        <strong>Top Performer:</strong> {summary.get('top_performer', 'N/A')} |
                        <strong>Most Undervalued:</strong> {summary.get('most_undervalued', 'N/A')} |
                        <strong>Avg P/E:</strong> {summary.get('avg_pe_ratio', 0):.1f}
                    </p>
                </div>

                <!-- Buy Recommendations -->
                {self.generate_recommendations_html(buy_recs, 'BUY')}

                <!-- Watch List -->
                {self.generate_recommendations_html(watch_recs, 'WATCH')}

                <!-- Key Developments -->
                <div class="section">
                    <h2 class="section-title">📰 Key Developments This Week</h2>
                    {self.generate_developments_html(developments)}
                </div>

                <!-- Investment Thesis Update -->
                <div class="section">
                    <h2 class="section-title">💡 Investment Thesis Update</h2>
                    <div style="background: #e7f3ff; padding: 20px; border-radius: 8px; border-left: 4px solid #007bff;">
                        <h3 style="margin-top: 0; color: #004085;">AI Datacenter Demand Accelerating</h3>
                        <ul style="margin: 10px 0;">
                            <li>Microsoft, Google, Amazon actively securing nuclear power agreements</li>
                            <li>Single AI training cluster requires 100MW+ continuous power</li>
                            <li>Nuclear provides 24/7 carbon-free baseload ideal for AI workloads</li>
                            <li>SMR deployments expected to begin 2028-2030</li>
                        </ul>
                        <p style="margin-bottom: 0;">
                            <strong>Key Catalyst:</strong> Watch for additional PPA announcements from major tech companies
                        </p>
                    </div>
                </div>

                <!-- Disclaimer -->
                <div class="disclaimer">
                    <strong>Important Disclaimer:</strong> This report is for informational purposes only and does not constitute investment advice.
                    Past performance is not indicative of future results. Always conduct your own research and consult with a qualified
                    financial advisor before making investment decisions. Nuclear energy investments carry significant risks including
                    regulatory, operational, and market risks.
                </div>

                <div class="footer">
                    <p>
                        Nuclear AI Investment Tracker v1.0<br>
                        Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br>
                        Next Report: {(datetime.now() + pd.Timedelta(days=7)).strftime('%B %d, %Y')}
                    </p>
                </div>
            </div>
        </body>
        </html>
        """

        return html

    def generate_recommendations_html(self, recommendations: List[Dict], action_type: str) -> str:
        """Generate HTML for recommendations section"""
        if not recommendations:
            return ""

        title = "🎯 Buy Recommendations" if action_type == "BUY" else "👀 Watch List"
        html = f'<div class="section"><h2 class="section-title">{title}</h2>'

        for rec in recommendations[:5]:  # Top 5 recommendations
            badge_class = "buy-badge" if action_type == "BUY" else "watch-badge"
            card_class = "buy-signal" if action_type == "BUY" else "watch-signal"
            risk_class = self.get_risk_class(rec.get('risk_level', 'MEDIUM'))

            html += f"""
            <div class="recommendation-card {card_class}">
                <div class="stock-header">
                    <div>
                        <span class="stock-ticker">{rec.get('ticker', 'N/A')}</span>
                        <span class="stock-name"> - {rec.get('company', 'Unknown')}</span>
                        <span class="risk-badge {risk_class}">Risk: {rec.get('risk_level', 'N/A')}</span>
                    </div>
                    <span class="action-badge {badge_class}">{action_type}</span>
                </div>

                <table class="valuation-table">
                    <tr>
                        <td><strong>Category:</strong></td>
                        <td>{rec.get('category', 'N/A')}</td>
                        <td><strong>Reason:</strong></td>
                        <td>{rec.get('reason', 'N/A')}</td>
                    </tr>
            """

            if action_type == "BUY":
                html += f"""
                    <tr>
                        <td><strong>Valuation Score:</strong></td>
                        <td>{rec.get('valuation_score', 0):.1f}/100</td>
                        <td><strong>P/E Ratio:</strong></td>
                        <td>{rec.get('pe_ratio', 0):.1f}</td>
                    </tr>
                    <tr>
                        <td><strong>Current Price:</strong></td>
                        <td>${rec.get('current_price', 0):.2f}</td>
                        <td><strong>Target Price:</strong></td>
                        <td>${rec.get('target_price', 0):.2f}</td>
                    </tr>
                    <tr>
                        <td><strong>Upside Potential:</strong></td>
                        <td colspan="3" class="{self.get_color_class(rec.get('upside_potential', 0))}">
                            {rec.get('upside_potential', 0):.1f}%
                        </td>
                    </tr>
                """
            else:  # WATCH
                html += f"""
                    <tr>
                        <td><strong>Week Change:</strong></td>
                        <td class="{self.get_color_class(rec.get('week_change', 0))}">
                            {rec.get('week_change', 0):.1f}%
                        </td>
                        <td><strong>Month Change:</strong></td>
                        <td class="{self.get_color_class(rec.get('month_change', 0))}">
                            {rec.get('month_change', 0):.1f}%
                        </td>
                    </tr>
                    <tr>
                        <td><strong>RSI:</strong></td>
                        <td colspan="3">{rec.get('rsi', 0):.1f}</td>
                    </tr>
                """

            html += "</table></div>"

        html += "</div>"
        return html

    def generate_developments_html(self, developments: List[Dict]) -> str:
        """Generate HTML for developments section"""
        if not developments:
            return "<p>No major developments this week.</p>"

        html = ""
        for dev in developments[:5]:
            impact_color = "#dc3545" if dev.get('impact_score', 0) >= 8 else "#ffc107" if dev.get('impact_score', 0) >= 5 else "#28a745"
            html += f"""
            <div class="development-item">
                <div class="development-headline">
                    {dev.get('headline', 'N/A')}
                    <span style="float: right; color: {impact_color}; font-size: 12px;">
                        Impact: {dev.get('impact_score', 0)}/10
                    </span>
                </div>
                <div class="development-details">
                    {dev.get('details', '')}
                    <br>
                    <span style="font-size: 12px;">
                        {dev.get('ticker', '')} | {dev.get('category', '')} | {dev.get('source', '')}
                    </span>
                </div>
            </div>
            """
        return html

    def get_color_class(self, value: float) -> str:
        """Get CSS class based on value"""
        if value > 0:
            return "positive"
        elif value < 0:
            return "negative"
        else:
            return "neutral"

    def get_risk_class(self, risk_level: str) -> str:
        """Get CSS class for risk level"""
        if "HIGH" in risk_level:
            return "risk-high"
        elif "LOW" in risk_level:
            return "risk-low"
        else:
            return "risk-medium"

    def send_email(self, subject: str, html_body: str, recipients: List[str],
                   sender_email: str, sender_password: str) -> bool:
        """Send email report"""
        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = sender_email
            message["To"] = ", ".join(recipients)

            # Create plain text version
            plain_text = self.generate_plain_text_report()
            text_part = MIMEText(plain_text, "plain")
            message.attach(text_part)

            # Add HTML version
            html_part = MIMEText(html_body, "html")
            message.attach(html_part)

            # Send email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(sender_email, sender_password)
                server.sendmail(sender_email, recipients, message.as_string())

            print(f"Email sent successfully to {len(recipients)} recipients")
            return True

        except Exception as e:
            print(f"Failed to send email: {e}")
            return False

    def generate_plain_text_report(self) -> str:
        """Generate plain text version of report"""
        return """
NUCLEAR AI INVESTMENT WEEKLY REPORT

This email contains an HTML version with complete analysis.
Please enable HTML viewing to see the full report with:
- Market overview and performance metrics
- Buy recommendations with valuation analysis
- Watch list with momentum indicators
- Key developments and news
- Updated investment thesis

If you cannot view HTML emails, please visit our web dashboard
or contact us for a PDF version of the report.

Nuclear AI Investment Tracker v1.0
        """

    def send_weekly_report(self, sender_email: str, sender_password: str,
                          recipients: List[str] = None) -> bool:
        """Main function to generate and send weekly report"""

        # Default recipients
        if not recipients:
            recipients = ["rrgu26@gmail.com", "alexosberg@gmail.com"]

        # Run analysis
        print("Running weekly analysis...")
        weekly_data = self.analyzer.run_weekly_analysis()

        # Generate HTML report
        print("Generating email report...")
        html_report = self.generate_html_report(weekly_data)

        # Send email
        subject = f"Nuclear AI Investment Report - Week of {datetime.now().strftime('%B %d, %Y')}"
        return self.send_email(subject, html_report, recipients, sender_email, sender_password)


if __name__ == "__main__":
    # For testing - you'll need to set these
    SENDER_EMAIL = os.getenv("GMAIL_EMAIL", "your-email@gmail.com")
    SENDER_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "your-app-password")

    reporter = NuclearEmailReporter()

    if SENDER_EMAIL != "your-email@gmail.com":
        success = reporter.send_weekly_report(SENDER_EMAIL, SENDER_PASSWORD)
        if success:
            print("Weekly report sent successfully!")
        else:
            print("Failed to send weekly report")
    else:
        print("Please set GMAIL_EMAIL and GMAIL_APP_PASSWORD environment variables")