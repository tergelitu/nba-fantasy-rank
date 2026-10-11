# NBA Fantasy Rank 2025-26

Fetches 2025-26 NBA per-game stats for every player, runs PCA over the nine fantasy categories
(FG%, FT%, 3PM, PTS, REB, AST, STL, BLK, TOV with turnovers inverted), ranks players by PC1
overall and by position, and builds a self-contained HTML report.

## Usage
```sh
pip install -r requirements.txt
python main.py
```
Then open `report/nba_fantasy_rank_2025_26.html`.

## Structure
```
main.py                 pipeline entry point
src/
  config.py             paths, season, features, filters, colors
  fetch.py              ESPN stats fetch
  ranking.py            filtering, PCA, overall and positional rank
  report.py             HTML report builder
  templates/report.html report UI (tables, plotly charts)
data/                   
report/                 
notebooks/              notebook version of the pipeline
```
