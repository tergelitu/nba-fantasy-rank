import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from .config import FEATURES, MIN_GAMES, MIN_MINUTES


def build_rankings(df):
    """Filter small samples, run PCA on the fantasy categories, rank by PC1 overall and by position."""
    df = df[(df['GP'] >= MIN_GAMES) & (df['MIN'] >= MIN_MINUTES)].dropna(subset=FEATURES + ['POSITION']).copy()
    X = df[FEATURES].copy()
    X['TOV'] = -X['TOV']  # fewer turnovers is better
    X_scaled = StandardScaler().fit_transform(X)
    pca = PCA(n_components=2)
    comp = pca.fit_transform(X_scaled)
    if np.corrcoef(comp[:, 0], X_scaled[:, FEATURES.index('PTS')])[0, 1] < 0:
        comp[:, 0] *= -1  # orient PC1 so higher = better
        pca.components_[0] *= -1
    df['PC1'], df['PC2'] = comp[:, 0], comp[:, 1]
    df = df.sort_values('PC1', ascending=False).reset_index(drop=True)
    df['RANK'] = df.index + 1
    df['POS_RANK'] = df.groupby('POSITION')['PC1'].rank(ascending=False, method='first').astype(int)
    return df, pca
