"""Fetch 2025-26 NBA per-game stats for all players from ESPN (stats.nba.com is often blocked)."""
import requests
import pandas as pd

from .config import RAW_CSV, SEASON

URL = "https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/statistics/byathlete"
RENAME = {
    'gamesPlayed': 'GP', 'avgMinutes': 'MIN', 'avgRebounds': 'REB', 'avgPoints': 'PTS',
    'avgFieldGoalsMade': 'FGM', 'avgFieldGoalsAttempted': 'FGA', 'fieldGoalPct': 'FG_PCT',
    'avgThreePointFieldGoalsMade': 'FG3M', 'avgThreePointFieldGoalsAttempted': 'FG3A',
    'threePointFieldGoalPct': 'FG3_PCT', 'avgFreeThrowsMade': 'FTM', 'avgFreeThrowsAttempted': 'FTA',
    'freeThrowPct': 'FT_PCT', 'avgAssists': 'AST', 'avgTurnovers': 'TOV',
    'avgSteals': 'STL', 'avgBlocks': 'BLK', 'avgFouls': 'PF',
    'doubleDouble': 'DD2', 'tripleDouble': 'TD3',
}


def fetch_season(season=SEASON, seasontype=2, limit=200):
    """season=2026 means 2025-26; seasontype 2=regular season, 3=playoffs."""
    rows, page = [], 1
    while True:
        r = requests.get(URL, timeout=30, headers={'User-Agent': 'Mozilla/5.0'}, params={
            'region': 'us', 'lang': 'en', 'contentorigin': 'espn', 'isqualified': 'false',
            'page': page, 'limit': limit, 'sort': 'offensive.avgPoints:desc',
            'season': season, 'seasontype': seasontype})
        r.raise_for_status()
        d = r.json()
        names = {c['name']: c['names'] for c in d['categories']}
        for a in d['athletes']:
            ath = a['athlete']
            row = {'PLAYER_ID': ath['id'], 'PLAYER_NAME': ath['displayName'],
                   'TEAM_ABBREVIATION': ath.get('teamShortName'),
                   'POSITION': ath.get('position', {}).get('abbreviation'), 'AGE': ath.get('age')}
            for c in a['categories']:
                for n, v in zip(names[c['name']], c['values']):
                    if n in RENAME:
                        row[RENAME[n]] = v
            rows.append(row)
        if page >= d['pagination']['pages']:
            break
        page += 1
    df = pd.DataFrame(rows)
    for c in ('FG_PCT', 'FG3_PCT', 'FT_PCT'):
        df[c] = df[c] / 100  # ESPN gives percentages as 0-100
    return df
