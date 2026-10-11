import json

import plotly.offline as pyo

from .config import FEATURES, POSITION_COLORS, TEMPLATE

COLS = ['RANK', 'POS_RANK', 'PLAYER_NAME', 'POSITION', 'TEAM_ABBREVIATION', 'GP', 'MIN', 'PC1', 'PC2',
        'PTS', 'REB', 'AST', 'STL', 'BLK', 'TOV', 'FG3M', 'FG_PCT', 'FT_PCT']


def build_html(df, pca):
    """Render the self-contained HTML report (plotly.js inlined, data embedded as JSON)."""
    payload = {
        'players': json.loads(df[COLS].round(4).to_json(orient='records')),
        'colors': POSITION_COLORS,
        'var': [float(v) for v in pca.explained_variance_ratio_],
        'loadings': {f: [float(pca.components_[0][i]), float(pca.components_[1][i])] for i, f in enumerate(FEATURES)},
    }
    template = TEMPLATE.read_text(encoding='utf8')
    return template.replace('/*PLOTLY*/', pyo.get_plotlyjs()).replace('/*DATA*/', json.dumps(payload))
