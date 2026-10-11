"""Run the full pipeline: fetch 2025-26 stats -> PCA rank -> HTML report."""
from src.config import DATA_DIR, MIN_GAMES, MIN_MINUTES, RANK_CSV, RAW_CSV, REPORT_DIR, REPORT_HTML
from src.fetch import fetch_season
from src.ranking import build_rankings
from src.report import build_html


def main():
    DATA_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    raw = fetch_season()
    raw.to_csv(RAW_CSV, index=False)
    ranked, pca = build_rankings(raw)
    print(f"Ranked {len(ranked)} of {len(raw)} players (GP>={MIN_GAMES}, MIN>={MIN_MINUTES})")
    print(f"PCA variance: PC1={pca.explained_variance_ratio_[0]:.1%}, PC2={pca.explained_variance_ratio_[1]:.1%}")
    print(ranked[['RANK', 'PLAYER_NAME', 'POSITION', 'TEAM_ABBREVIATION', 'PC1']].head(10).to_string(index=False))
    ranked.to_csv(RANK_CSV, index=False)
    REPORT_HTML.write_text(build_html(ranked, pca), encoding='utf8')
    print('Wrote', REPORT_HTML)


if __name__ == '__main__':
    main()
