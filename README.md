# Nuclear AI Investment Tracker

An automated system for tracking nuclear energy investments driven by AI datacenter power demand. Provides weekly email reports with comprehensive valuation analysis, market developments, and investment recommendations.

## Features

- **Comprehensive Stock Analysis**: Tracks 25+ nuclear-related stocks with detailed valuation metrics
- **Weekly Email Reports**: Automated HTML reports every Sunday at 8:00 AM
- **Development Tracking**: Monitors news, deals, and regulatory developments
- **Valuation Scoring**: Proprietary scoring system for identifying undervalued opportunities
- **Risk Assessment**: Categorizes investments by risk level and potential returns
- **Automated Scheduling**: Set-and-forget system with health monitoring

## Investment Universe

### Tier 1: Pure Nuclear Utilities
- **CEG** - Constellation Energy (Core holding)
- **VST** - Vistra Corp (Core holding)

### Tier 2: Mixed Utilities with Nuclear
- **NEE** - NextEra Energy
- **DUK** - Duke Energy
- **SO** - Southern Company
- **D** - Dominion Energy
- **ETR** - Entergy
- **XEL** - Xcel Energy
- **PEG** - Public Service Enterprise
- **AEP** - American Electric Power

### Tier 3: SMR & Nuclear Technology
- **SMR** - NuScale Power (Growth play)
- **OKLO** - Oklo Inc (Speculative)
- **BWR** - BWX Technologies (Growth play)
- **FLR** - Fluor Corp (Construction)

### Tier 4: Uranium Plays
- **CCJ** - Cameco (Core uranium)
- **NXE** - NexGen Energy (Growth)
- **DNN** - Denison Mines (Speculative)
- **UUUU** - Energy Fuels (Speculative)
- **UEC** - Uranium Energy Corp (Speculative)

### Tier 5: Related Plays & ETFs
- **TLN** - Talen Energy
- **GE** - General Electric
- **URA** - Global X Uranium ETF
- **NLR** - VanEck Nuclear Energy ETF

## Installation & Setup

### 1. Run Setup Script
```bash
python setup_nuclear_tracker.py
```

### 2. Configure Gmail Credentials

**Enable App Password:**
1. Go to Google Account settings
2. Security → 2-Factor Authentication (enable if not already)
3. Security → App passwords
4. Generate password for "Mail"

**Set Environment Variables (Windows):**
```cmd
setx GMAIL_EMAIL "your-email@gmail.com"
setx GMAIL_APP_PASSWORD "your-16-digit-app-password"
```

**Restart your terminal after setting variables**

### 3. Test the System
```bash
python nuclear_scheduler.py --test
```

### 4. Start Automated Scheduler
```bash
python nuclear_scheduler.py --start
```

## Email Recipients

The system automatically sends reports to:
- rrgu26@gmail.com
- alexosberg@gmail.com

## Report Content

### Weekly Reports Include:

**📊 Market Overview**
- Average weekly/YTD returns
- Valuation scores
- Market sentiment indicators
- Top/worst performers

**🎯 Buy Recommendations**
- Stocks with valuation scores >70
- P/E ratios and target prices
- Upside potential analysis
- Risk level assessment

**👀 Watch List**
- Momentum plays with positive trends
- Technical indicators (RSI, volume)
- Recent price movements

**📰 Key Developments**
- New PPA announcements
- Regulatory approvals
- Major price movements (>5%)
- Industry news and catalysts

**💡 Investment Thesis Updates**
- AI datacenter demand trends
- Nuclear capacity utilization
- Regulatory developments
- Market catalysts

## Valuation Methodology

**Scoring Factors (0-100 scale):**
- P/E ratio relative to nuclear utility sector (15-25 typical)
- Forward vs trailing P/E (growth indication)
- PEG ratio (<1 undervalued, >2 overvalued)
- Price-to-book ratio (nuclear assets are capital intensive)
- Return on Equity (efficiency metric)
- Analyst price targets vs current price
- Technical momentum (RSI, recent performance)

**Risk Assessment:**
- **LOW-MEDIUM**: Core utilities (CEG, NEE, DUK)
- **MEDIUM**: Satellite utilities, equipment plays
- **MEDIUM-HIGH**: Growth uranium plays
- **HIGH**: SMR technology, speculative uranium

## Automation Schedule

- **Weekly Reports**: Every Sunday at 8:00 AM
- **Monthly Summaries**: First Sunday of each month at 9:00 AM
- **Health Checks**: Daily at 7:00 AM
- **Error Notifications**: Immediate upon system issues

## Investment Thesis

### Core Thesis: AI Drives Nuclear Renaissance

**Demand Drivers:**
- Single AI training cluster requires 100MW+ continuous power
- ChatGPT-scale models need 10-100MW 24/7 baseload
- Tech companies need carbon-free energy for ESG commitments
- Nuclear provides reliability that batteries cannot match

**Supply Constraints:**
- Only 93 operating reactors in US
- New construction takes 10+ years
- SMRs could deploy by 2028-2030
- Uranium supply crunch emerging

**Recent Catalysts:**
- Microsoft-Constellation Three Mile Island restart ($1.6B)
- Amazon-Talen Susquehanna datacenter deal ($650M)
- Google-Kairos SMR development agreement
- Oracle commits to three SMR-powered datacenters

### Timeline
- **2024-2025**: Accumulation phase before mainstream adoption
- **2026-2028**: Momentum phase as AI demand becomes obvious
- **2028-2030**: SMR deployment phase
- **2030+**: Full nuclear renaissance expansion

## File Structure

```
nuclear-investment-tracker/
├── nuclear_weekly_analyzer.py    # Core analysis engine
├── nuclear_email_reporter.py     # Email report generation
├── nuclear_scheduler.py          # Automation scheduler
├── setup_nuclear_tracker.py      # Installation script
├── start_nuclear_tracker.bat     # Windows batch file to start
├── test_nuclear_report.bat       # Windows batch file to test
├── check_nuclear_status.bat      # Windows batch file for status
├── nuclear_weekly_tracker.db     # SQLite database (created automatically)
├── nuclear_scheduler.log         # Log file (created automatically)
└── README.md                     # This file
```

## Usage Commands

**Start Scheduler:**
```bash
python nuclear_scheduler.py --start
```

**Run Test Report:**
```bash
python nuclear_scheduler.py --test
```

**Check Status:**
```bash
python nuclear_scheduler.py --status
```

**Or use batch files (Windows):**
- Double-click `start_nuclear_tracker.bat`
- Double-click `test_nuclear_report.bat`
- Double-click `check_nuclear_status.bat`

## Database Schema

The system uses SQLite with these main tables:

**weekly_snapshots**: Stock metrics and valuation data
**nuclear_developments**: News, deals, and regulatory updates
**nuclear_deals**: PPA tracking and deal database
**report_log**: Email delivery tracking

## Monitoring & Logs

- **Log File**: `nuclear_scheduler.log`
- **Database**: `nuclear_weekly_tracker.db`
- **Health Checks**: Daily system verification
- **Error Alerts**: Automatic email notifications

## Troubleshooting

**Email not sending:**
1. Verify GMAIL_EMAIL and GMAIL_APP_PASSWORD are set
2. Check that 2-Factor Authentication is enabled
3. Ensure App Password is 16 digits
4. Restart terminal after setting variables

**Missing data:**
1. Check internet connectivity
2. Verify yfinance API is accessible
3. Some tickers may be temporarily unavailable

**Scheduler not running:**
1. Check log file for errors
2. Verify all dependencies installed
3. Run test report first to debug issues

## Dependencies

- Python 3.7+
- yfinance >= 0.2.0
- pandas >= 2.0.0
- numpy >= 1.24.0
- schedule >= 1.2.0
- sqlite3 (built-in)
- smtplib (built-in)

## Disclaimer

This system is for informational purposes only and does not constitute investment advice. Nuclear energy investments carry significant risks including regulatory, operational, and market risks. Past performance is not indicative of future results. Always conduct your own research and consult with a qualified financial advisor before making investment decisions.

## Support

For issues or questions:
1. Check the log file: `nuclear_scheduler.log`
2. Run system test: `python setup_nuclear_tracker.py`
3. Verify environment variables are set correctly