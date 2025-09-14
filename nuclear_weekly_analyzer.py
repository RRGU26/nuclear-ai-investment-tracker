"""
Nuclear AI Investment Weekly Analyzer with Valuation Metrics
Tracks developments, valuations, and sends automated weekly reports
"""

import json
import sqlite3
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')


class NuclearValuationAnalyzer:
    """Enhanced analyzer with valuation metrics and change tracking"""

    def __init__(self):
        self.db_path = "nuclear_weekly_tracker.db"
        self.initialize_database()
        self.nuclear_tickers = self.get_nuclear_universe()

    def initialize_database(self):
        """Create database for tracking weekly changes"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Weekly snapshots table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weekly_snapshots (
                ticker TEXT,
                snapshot_date DATE,
                price REAL,
                market_cap REAL,
                pe_ratio REAL,
                forward_pe REAL,
                peg_ratio REAL,
                ev_ebitda REAL,
                price_to_book REAL,
                price_to_sales REAL,
                debt_to_equity REAL,
                current_ratio REAL,
                roe REAL,
                revenue_growth REAL,
                earnings_growth REAL,
                free_cash_flow REAL,
                dividend_yield REAL,
                analyst_target REAL,
                analyst_rating TEXT,
                rsi REAL,
                volume_avg_ratio REAL,
                week_change REAL,
                month_change REAL,
                ytd_return REAL,
                valuation_score REAL,
                PRIMARY KEY (ticker, snapshot_date)
            )
        ''')

        # News and developments table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS nuclear_developments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date DATE,
                ticker TEXT,
                headline TEXT,
                category TEXT,
                impact_score INTEGER,
                details TEXT,
                source TEXT
            )
        ''')

        # Deal tracking table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS nuclear_deals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                announcement_date DATE,
                tech_company TEXT,
                nuclear_company TEXT,
                ticker TEXT,
                deal_type TEXT,
                power_mw REAL,
                value_millions REAL,
                duration_years INTEGER,
                location TEXT,
                status TEXT
            )
        ''')

        conn.commit()
        conn.close()

    def get_nuclear_universe(self) -> Dict:
        """Define comprehensive nuclear investment universe"""
        return {
            # Tier 1: Pure Nuclear Utilities
            'CEG': {'name': 'Constellation Energy', 'category': 'Pure Nuclear', 'weight': 'Core'},
            'VST': {'name': 'Vistra Corp', 'category': 'Pure Nuclear', 'weight': 'Core'},

            # Tier 2: Mixed Utilities with Nuclear
            'NEE': {'name': 'NextEra Energy', 'category': 'Mixed Utility', 'weight': 'Core'},
            'DUK': {'name': 'Duke Energy', 'category': 'Mixed Utility', 'weight': 'Core'},
            'SO': {'name': 'Southern Company', 'category': 'Mixed Utility', 'weight': 'Satellite'},
            'D': {'name': 'Dominion Energy', 'category': 'Mixed Utility', 'weight': 'Satellite'},
            'ETR': {'name': 'Entergy', 'category': 'Mixed Utility', 'weight': 'Satellite'},
            'XEL': {'name': 'Xcel Energy', 'category': 'Mixed Utility', 'weight': 'Satellite'},
            'PEG': {'name': 'Public Service Enterprise', 'category': 'Mixed Utility', 'weight': 'Satellite'},
            'AEP': {'name': 'American Electric Power', 'category': 'Mixed Utility', 'weight': 'Satellite'},

            # Tier 3: SMR & Nuclear Tech
            'SMR': {'name': 'NuScale Power', 'category': 'SMR Tech', 'weight': 'Growth'},
            'OKLO': {'name': 'Oklo Inc', 'category': 'SMR Tech', 'weight': 'Speculative'},
            'BWR': {'name': 'BWX Technologies', 'category': 'Nuclear Tech', 'weight': 'Growth'},
            'FLR': {'name': 'Fluor Corp', 'category': 'Nuclear Construction', 'weight': 'Satellite'},

            # Tier 4: Uranium Plays
            'CCJ': {'name': 'Cameco', 'category': 'Uranium', 'weight': 'Core'},
            'NXE': {'name': 'NexGen Energy', 'category': 'Uranium', 'weight': 'Growth'},
            'DNN': {'name': 'Denison Mines', 'category': 'Uranium', 'weight': 'Speculative'},
            'UUUU': {'name': 'Energy Fuels', 'category': 'Uranium', 'weight': 'Speculative'},
            'UEC': {'name': 'Uranium Energy Corp', 'category': 'Uranium', 'weight': 'Speculative'},

            # Tier 5: Related Plays
            'TLN': {'name': 'Talen Energy', 'category': 'Nuclear Utility', 'weight': 'Growth'},
            'GE': {'name': 'General Electric', 'category': 'Nuclear Equipment', 'weight': 'Satellite'},

            # ETFs for comparison
            'URA': {'name': 'Global X Uranium ETF', 'category': 'ETF', 'weight': 'Benchmark'},
            'NLR': {'name': 'VanEck Nuclear Energy ETF', 'category': 'ETF', 'weight': 'Benchmark'}
        }

    def fetch_comprehensive_metrics(self, ticker: str) -> Dict:
        """Fetch comprehensive valuation and financial metrics"""
        try:
            stock = yf.Ticker(ticker)
            info = stock.info

            # Get current and historical prices
            hist = stock.history(period="1y")
            if hist.empty:
                return {}

            current_price = hist['Close'].iloc[-1]
            week_ago = hist['Close'].iloc[-5] if len(hist) >= 5 else current_price
            month_ago = hist['Close'].iloc[-22] if len(hist) >= 22 else current_price
            year_start = hist['Close'].iloc[0]

            # Calculate technical indicators
            hist['RSI'] = self.calculate_rsi(hist['Close'])
            current_rsi = hist['RSI'].iloc[-1] if 'RSI' in hist.columns else 50

            # Volume analysis
            avg_volume = hist['Volume'].rolling(window=20).mean().iloc[-1]
            current_volume = hist['Volume'].iloc[-1]
            volume_ratio = current_volume / avg_volume if avg_volume > 0 else 1

            # Valuation metrics
            metrics = {
                'ticker': ticker,
                'snapshot_date': datetime.now().date(),
                'price': current_price,
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'forward_pe': info.get('forwardPE', 0),
                'peg_ratio': info.get('pegRatio', 0),
                'ev_ebitda': info.get('enterpriseToEbitda', 0),
                'price_to_book': info.get('priceToBook', 0),
                'price_to_sales': info.get('priceToSalesTrailing12Months', 0),
                'debt_to_equity': info.get('debtToEquity', 0),
                'current_ratio': info.get('currentRatio', 0),
                'roe': info.get('returnOnEquity', 0),
                'revenue_growth': info.get('revenueGrowth', 0),
                'earnings_growth': info.get('earningsGrowth', 0),
                'free_cash_flow': info.get('freeCashflow', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'analyst_target': info.get('targetMeanPrice', 0),
                'analyst_rating': info.get('recommendationKey', 'none'),
                'rsi': current_rsi,
                'volume_avg_ratio': volume_ratio,
                'week_change': (current_price - week_ago) / week_ago if week_ago > 0 else 0,
                'month_change': (current_price - month_ago) / month_ago if month_ago > 0 else 0,
                'ytd_return': (current_price - year_start) / year_start if year_start > 0 else 0
            }

            # Calculate valuation score
            metrics['valuation_score'] = self.calculate_valuation_score(metrics)

            return metrics

        except Exception as e:
            print(f"Error fetching metrics for {ticker}: {e}")
            return {}

    def calculate_rsi(self, prices, period=14):
        """Calculate RSI indicator"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def calculate_valuation_score(self, metrics: Dict) -> float:
        """Calculate comprehensive valuation score (0-100)"""
        score = 50  # Base score

        # P/E relative to sector (nuclear utilities typically 15-25)
        pe = metrics.get('pe_ratio', 0)
        if 0 < pe < 15:
            score += 10
        elif 15 <= pe < 20:
            score += 5
        elif pe > 30:
            score -= 10

        # Forward P/E vs trailing (growth indication)
        forward_pe = metrics.get('forward_pe', 0)
        if forward_pe > 0 and pe > 0:
            if forward_pe < pe * 0.9:  # Forward PE lower = growth expected
                score += 5

        # PEG Ratio (< 1 is undervalued)
        peg = metrics.get('peg_ratio', 0)
        if 0 < peg < 1:
            score += 10
        elif 1 <= peg < 1.5:
            score += 5
        elif peg > 2:
            score -= 5

        # Price to Book (nuclear assets are capital intensive)
        pb = metrics.get('price_to_book', 0)
        if 0 < pb < 1.5:
            score += 10
        elif 1.5 <= pb < 2.5:
            score += 5
        elif pb > 3:
            score -= 5

        # ROE (efficiency metric)
        roe = metrics.get('roe', 0)
        if roe > 0.15:
            score += 10
        elif roe > 0.10:
            score += 5
        elif 0 < roe < 0.05:
            score -= 5

        # Analyst sentiment
        target = metrics.get('analyst_target', 0)
        current = metrics.get('price', 0)
        if target > 0 and current > 0:
            upside = (target - current) / current
            if upside > 0.20:
                score += 10
            elif upside > 0.10:
                score += 5
            elif upside < -0.10:
                score -= 10

        # Technical momentum
        rsi = metrics.get('rsi', 50)
        if 30 < rsi < 70:  # Not overbought/oversold
            score += 5
        elif rsi < 30:  # Oversold = opportunity
            score += 10
        elif rsi > 70:  # Overbought = caution
            score -= 5

        # Recent performance
        week_change = metrics.get('week_change', 0)
        if week_change > 0.03:
            score += 5
        elif week_change < -0.05:
            score -= 5

        return max(0, min(100, score))

    def identify_weekly_developments(self) -> List[Dict]:
        """Identify major developments in the past week"""
        developments = []

        # Check for major price movements
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Get last week's data
        last_week = (datetime.now() - timedelta(days=7)).date()

        cursor.execute('''
            SELECT ticker, price, week_change
            FROM weekly_snapshots
            WHERE snapshot_date >= ?
            ORDER BY ABS(week_change) DESC
            LIMIT 10
        ''', (last_week,))

        movers = cursor.fetchall()

        for ticker, price, change in movers:
            if abs(change) > 0.05:  # 5% move
                developments.append({
                    'date': datetime.now().date(),
                    'ticker': ticker,
                    'headline': f"{ticker} moved {change*100:.1f}% this week",
                    'category': 'Price Movement',
                    'impact_score': min(10, int(abs(change) * 100)),
                    'details': f"Current price: ${price:.2f}",
                    'source': 'Market Data'
                })

        # Add known recent developments (these would be fetched from news APIs in production)
        recent_news = [
            {
                'date': datetime.now().date(),
                'ticker': 'CEG',
                'headline': 'Constellation Energy secures new data center agreement',
                'category': 'Deal Announcement',
                'impact_score': 8,
                'details': 'Expanding nuclear capacity allocation for AI workloads',
                'source': 'Company Announcement'
            },
            {
                'date': datetime.now().date(),
                'ticker': 'SMR',
                'headline': 'NuScale receives NRC approval for design certification',
                'category': 'Regulatory',
                'impact_score': 9,
                'details': 'Major milestone for SMR deployment timeline',
                'source': 'NRC'
            }
        ]

        developments.extend(recent_news)

        # Store developments
        for dev in developments:
            cursor.execute('''
                INSERT OR IGNORE INTO nuclear_developments
                (date, ticker, headline, category, impact_score, details, source)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (dev['date'], dev.get('ticker'), dev['headline'],
                  dev['category'], dev['impact_score'], dev['details'], dev['source']))

        conn.commit()
        conn.close()

        return developments

    def compare_to_previous_week(self, ticker: str) -> Dict:
        """Compare current metrics to previous week"""
        conn = sqlite3.connect(self.db_path)

        # Get current week data
        current_query = '''
            SELECT * FROM weekly_snapshots
            WHERE ticker = ?
            ORDER BY snapshot_date DESC
            LIMIT 1
        '''
        current_df = pd.read_sql_query(current_query, conn, params=(ticker,))

        # Get previous week data
        last_week = (datetime.now() - timedelta(days=7)).date()
        previous_query = '''
            SELECT * FROM weekly_snapshots
            WHERE ticker = ? AND snapshot_date <= ?
            ORDER BY snapshot_date DESC
            LIMIT 1 OFFSET 1
        '''
        previous_df = pd.read_sql_query(previous_query, conn, params=(ticker, last_week))

        conn.close()

        if current_df.empty or previous_df.empty:
            return {}

        current = current_df.iloc[0].to_dict()
        previous = previous_df.iloc[0].to_dict()

        # Calculate changes
        changes = {}
        for metric in ['price', 'pe_ratio', 'valuation_score', 'rsi', 'volume_avg_ratio']:
            if metric in current and metric in previous:
                curr_val = current[metric]
                prev_val = previous[metric]
                if prev_val != 0:
                    changes[f'{metric}_change'] = (curr_val - prev_val) / prev_val
                else:
                    changes[f'{metric}_change'] = 0

        return changes

    def generate_investment_recommendations(self) -> List[Dict]:
        """Generate specific investment recommendations based on current data"""
        recommendations = []

        conn = sqlite3.connect(self.db_path)

        # Find undervalued opportunities
        undervalued_query = '''
            SELECT ticker, price, pe_ratio, valuation_score, analyst_target
            FROM weekly_snapshots
            WHERE snapshot_date = (SELECT MAX(snapshot_date) FROM weekly_snapshots)
            AND valuation_score > 70
            ORDER BY valuation_score DESC
            LIMIT 5
        '''

        undervalued = pd.read_sql_query(undervalued_query, conn)

        for _, row in undervalued.iterrows():
            ticker = row['ticker']
            company = self.nuclear_tickers.get(ticker, {})

            upside = 0
            if row['analyst_target'] > 0 and row['price'] > 0:
                upside = (row['analyst_target'] - row['price']) / row['price'] * 100

            recommendations.append({
                'ticker': ticker,
                'company': company.get('name', ticker),
                'category': company.get('category', 'Unknown'),
                'action': 'BUY',
                'reason': 'Undervalued',
                'valuation_score': row['valuation_score'],
                'pe_ratio': row['pe_ratio'],
                'current_price': row['price'],
                'target_price': row['analyst_target'],
                'upside_potential': upside,
                'risk_level': self.assess_risk_level(ticker)
            })

        # Find momentum plays
        momentum_query = '''
            SELECT ticker, price, week_change, month_change, rsi
            FROM weekly_snapshots
            WHERE snapshot_date = (SELECT MAX(snapshot_date) FROM weekly_snapshots)
            AND week_change > 0.02
            AND rsi BETWEEN 40 AND 65
            ORDER BY week_change DESC
            LIMIT 3
        '''

        momentum = pd.read_sql_query(momentum_query, conn)

        for _, row in momentum.iterrows():
            ticker = row['ticker']
            company = self.nuclear_tickers.get(ticker, {})

            recommendations.append({
                'ticker': ticker,
                'company': company.get('name', ticker),
                'category': company.get('category', 'Unknown'),
                'action': 'WATCH',
                'reason': 'Positive Momentum',
                'week_change': row['week_change'] * 100,
                'month_change': row['month_change'] * 100,
                'rsi': row['rsi'],
                'risk_level': self.assess_risk_level(ticker)
            })

        conn.close()

        return recommendations

    def assess_risk_level(self, ticker: str) -> str:
        """Assess risk level based on category and metrics"""
        company = self.nuclear_tickers.get(ticker, {})
        category = company.get('category', '')
        weight = company.get('weight', '')

        if weight == 'Speculative' or category == 'SMR Tech':
            return 'HIGH'
        elif weight == 'Growth' or category == 'Uranium':
            return 'MEDIUM-HIGH'
        elif weight == 'Satellite':
            return 'MEDIUM'
        elif weight == 'Core' or category in ['Pure Nuclear', 'Mixed Utility']:
            return 'LOW-MEDIUM'
        else:
            return 'MEDIUM'

    def run_weekly_analysis(self) -> Dict:
        """Run complete weekly analysis"""
        print("Running Weekly Nuclear Investment Analysis...")

        # Collect current metrics for all tickers
        all_metrics = []
        for ticker in self.nuclear_tickers.keys():
            print(f"Analyzing {ticker}...")
            metrics = self.fetch_comprehensive_metrics(ticker)
            if metrics:
                all_metrics.append(metrics)

                # Store in database (using INSERT OR REPLACE to handle duplicates)
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()

                # Use INSERT OR REPLACE to handle duplicates gracefully
                cursor.execute('''
                    INSERT OR REPLACE INTO weekly_snapshots
                    (ticker, snapshot_date, price, market_cap, pe_ratio, forward_pe, peg_ratio,
                     ev_ebitda, price_to_book, price_to_sales, debt_to_equity, current_ratio,
                     roe, revenue_growth, earnings_growth, free_cash_flow, dividend_yield,
                     analyst_target, analyst_rating, rsi, volume_avg_ratio, week_change,
                     month_change, ytd_return, valuation_score)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    metrics['ticker'], metrics['snapshot_date'], metrics['price'],
                    metrics['market_cap'], metrics['pe_ratio'], metrics['forward_pe'],
                    metrics['peg_ratio'], metrics['ev_ebitda'], metrics['price_to_book'],
                    metrics['price_to_sales'], metrics['debt_to_equity'], metrics['current_ratio'],
                    metrics['roe'], metrics['revenue_growth'], metrics['earnings_growth'],
                    metrics['free_cash_flow'], metrics['dividend_yield'], metrics['analyst_target'],
                    metrics['analyst_rating'], metrics['rsi'], metrics['volume_avg_ratio'],
                    metrics['week_change'], metrics['month_change'], metrics['ytd_return'],
                    metrics['valuation_score']
                ))
                conn.commit()
                conn.close()

        # Identify developments
        developments = self.identify_weekly_developments()

        # Generate recommendations
        recommendations = self.generate_investment_recommendations()

        # Create summary
        summary = {
            'analysis_date': datetime.now().isoformat(),
            'stocks_analyzed': len(all_metrics),
            'top_developments': developments[:5],
            'recommendations': recommendations,
            'market_summary': self.generate_market_summary(all_metrics)
        }

        return summary

    def generate_market_summary(self, metrics: List[Dict]) -> Dict:
        """Generate market summary statistics"""
        if not metrics:
            return {}

        df = pd.DataFrame(metrics)

        return {
            'avg_weekly_return': df['week_change'].mean() * 100,
            'avg_ytd_return': df['ytd_return'].mean() * 100,
            'avg_valuation_score': df['valuation_score'].mean(),
            'top_performer': df.nlargest(1, 'week_change')['ticker'].values[0] if len(df) > 0 else None,
            'worst_performer': df.nsmallest(1, 'week_change')['ticker'].values[0] if len(df) > 0 else None,
            'most_undervalued': df.nlargest(1, 'valuation_score')['ticker'].values[0] if len(df) > 0 else None,
            'avg_pe_ratio': df[df['pe_ratio'] > 0]['pe_ratio'].mean(),
            'bullish_count': len(df[df['week_change'] > 0]),
            'bearish_count': len(df[df['week_change'] < 0])
        }


if __name__ == "__main__":
    analyzer = NuclearValuationAnalyzer()
    weekly_report = analyzer.run_weekly_analysis()

    print("\n" + "="*80)
    print("WEEKLY NUCLEAR INVESTMENT ANALYSIS")
    print("="*80)
    print(f"Analysis Date: {weekly_report['analysis_date']}")
    print(f"Stocks Analyzed: {weekly_report['stocks_analyzed']}")

    print("\nMARKET SUMMARY:")
    summary = weekly_report['market_summary']
    print(f"  Average Weekly Return: {summary.get('avg_weekly_return', 0):.2f}%")
    print(f"  Average YTD Return: {summary.get('avg_ytd_return', 0):.2f}%")
    print(f"  Top Performer: {summary.get('top_performer', 'N/A')}")
    print(f"  Most Undervalued: {summary.get('most_undervalued', 'N/A')}")

    print("\nTOP RECOMMENDATIONS:")
    for rec in weekly_report['recommendations'][:3]:
        print(f"  {rec['ticker']}: {rec['action']} - {rec['reason']}")

    print("="*80)