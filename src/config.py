from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'
REPORT_DIR = ROOT / 'report'
TEMPLATE = ROOT / 'src' / 'templates' / 'report.html'

RAW_CSV = DATA_DIR / 'raw_stats.csv'
RANK_CSV = DATA_DIR / 'fantasy_rank.csv'
REPORT_HTML = REPORT_DIR / 'nba_fantasy_rank_2025_26.html'

SEASON = 2026  # ESPN season key: 2026 = 2025-26
FEATURES = ['FG_PCT', 'FT_PCT', 'FG3M', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'TOV']
MIN_GAMES = 20      # drop tiny-sample players that distort the PCA
MIN_MINUTES = 10
POSITION_COLORS = {'G': '#ff5d73', 'F': '#2ee6c5', 'C': '#a78bfa'}
