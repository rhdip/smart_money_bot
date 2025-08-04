"""
Enhanced configuration with Dynamic Big-Mover Screener support
"""
import os

# Base instruments (always monitored)
BASE_INSTRUMENTS = ['NIFTY', 'BANKNIFTY']

# Dynamic big-mover screening configuration
BIGMOVER_SCREENER = {
    'enabled': True,
    'refresh_interval_seconds': 180,    # 3 minutes
    'lookback_minutes': 15,             # Movement detection window
    'min_score_threshold': 30,          # Minimum score to be considered
    'max_candidates': 8,                # Maximum stocks to monitor
    'price_breakout_window': 20         # Bars for breakout detection
}

# Signal quality thresholds
MIN_CONFIDENCE_SCORE = 70
OI_CHANGE_THRESHOLD = 20
VOLUME_MULTIPLIER = 2.0

# Big-mover signal adjustments
BIGMOVER_ADJUSTMENTS = {
    'confidence_discount': 10,          # Lower threshold by 10% for big movers
    'aggressive_sl_pct': 0.75,         # 25% stop loss for big movers
    'aggressive_tp_pct': 1.8,          # 80% target for big movers
    'min_oi_threshold': 500,           # Lower OI requirement
    'min_volume_threshold': 250        # Lower volume requirement
}

# Position management settings  
POSITION_MANAGEMENT = {
    'take_profit_pct': 0.45,           # 45% profit target
    'stop_loss_pct': 0.22,             # 22% stop loss
    'time_limit_minutes': 90,          # 90-minute maximum hold
    'monitoring_interval_sec': 5       # Check positions every 5 seconds
}

# Expiry day adjustments
EXPIRY_DAY_ADJUSTMENTS = {
    'stop_loss_multiplier': 1.8,       # 22% -> 40%
    'take_profit_multiplier': 1.3,     # 45% -> 59%
    'confidence_boost': 10,             # 70% -> 80%
    'time_limit_reduction': 0.67,      # 90min -> 60min
    'pin_risk_buffer_pct': 2.0,        # Avoid strikes within 2% of spot
    'cutoff_time_hour': 14,            # Stop new trades after 2:30 PM
    'cutoff_time_minute': 30
}

# API rate limiting
RATE_LIMITING = {
    'market_open_delay': 2.0,          # 2 seconds during market hours
    'extended_hours_delay': 5.0,       # 5 seconds during extended hours
    'market_closed_delay': 15.0        # 15 seconds when market closed
}

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.path.join(BASE_DIR, "logs")
DATA_DIR = os.path.join(BASE_DIR, "data")
CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")

os.makedirs(LOGS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

# Pre-open screening (optional, now secondary to dynamic screening)
PREOPEN_ENABLED = True

# F&O Universe (fallback list if API fails)
FNO_FALLBACK_UNIVERSE = [
    'RELIANCE', 'TCS', 'HDFCBANK', 'ICICIBANK', 'HINDUNILVR',
    'INFY', 'ITC', 'SBIN', 'BHARTIARTL', 'KOTAKBANK', 'LT',
    'AXISBANK', 'MARUTI', 'ASIANPAINT', 'NESTLEIND', 'HCLTECH',
    'WIPRO', 'ULTRACEMCO', 'TITAN', 'BAJFINANCE', 'SUNPHARMA',
    'ONGC', 'NTPC', 'POWERGRID', 'TECHM', 'TATASTEEL', 'JSWSTEEL',
    'INDUSINDBK', 'ADANIENT', 'TATAMOTORS', 'COALINDIA', 'HEROMOTOCO',
    'DRREDDY', 'EICHERMOT', 'BAJAJFINSV', 'GRASIM', 'BRITANNIA',
    'DIVISLAB', 'TATACONSUM', 'CIPLA', 'APOLLOHOSP', 'HINDALCO',
    'DMART', 'KAYNES'  # Add recent big movers to fallback list
]
