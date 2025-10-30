import requests
import pandas as pd
import time
import warnings
import os
import pickle
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.cm as cm
import matplotlib.colors as mcolors

pd.set_option('display.max_columns', 500)
pd.set_option('display.max_rows', 500)
pd.options.display.float_format = '{:,.4f}'.format
warnings.filterwarnings('ignore')

def get_all_nba_players():
    """
    Get ALL NBA players using the public NBA stats API
    """
    try:
        print("Fetching ALL NBA players from public API...")
        url = "https://stats.nba.com/stats/leagueleaders"
        params = {
            'LeagueID': '00',
            'PerMode': 'PerGame',
            'Scope': 'S',
            'Season': '2025-26',
            'SeasonType': 'Regular Season',
            'StatCategory': 'PTS',
            'ActiveFlag': 'No',
        }
        headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive',
            'Host': 'stats.nba.com',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'x-nba-stats-origin': 'stats',
            'x-nba-stats-token': 'true',
            'Referer': 'https://www.nba.com/'
        }
        response = requests.get(url, params=params, headers=headers, timeout=30)
        if response.status_code == 200:
            data = response.json()
            headers_list = data['resultSet']['headers']
            rows = data['resultSet']['rowSet']
            df = pd.DataFrame(rows, columns=headers_list)
            print(f"Successfully retrieved {len(df)} players")
            return df
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"Error fetching NBA stats: {e}")
        return None

def get_all_active_players():
    """
    Alternative method to get all active NBA players
    """
    try:
        print("Fetching all active NBA players...")
        url = "https://stats.nba.com/stats/playerindex"
        params = {
            'College': '',
            'Country': '',
            'DraftPick': '',
            'DraftYear': '',
            'Height': '',
            'Historical': 0,
            'LeagueID': '00',
            'Season': '2025-26',
            'SeasonType': 'Regular Season',
            'TeamID': 0,
            'Weight': ''
        }
        headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive',
            'Host': 'stats.nba.com',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'x-nba-stats-origin': 'stats',
            'x-nba-stats-token': 'true',
            'Referer': 'https://www.nba.com/'
        }
        response = requests.get(url, params=params, headers=headers, timeout=30)
        if response.status_code == 200:
            data = response.json()
            headers_list = data['resultSets'][0]['headers']
            rows = data['resultSets'][0]['rowSet']
            df = pd.DataFrame(rows, columns=headers_list)
            print(f"Successfully retrieved {len(df)} active players")
            return df
        else:
            print(f"Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error fetching player details: {e}")
        return None

def get_comprehensive_player_stats():
    """
    Get comprehensive stats for all players who have played this season
    """
    try:
        print("Fetching comprehensive player stats...")
        url = "https://stats.nba.com/stats/leaguedashplayerstats"
        params = {
            'College': '',
            'Conference': '',
            'Country': '',
            'DateFrom': '',
            'DateTo': '',
            'Division': '',
            'DraftPick': '',
            'DraftYear': '',
            'GameScope': '',
            'GameSegment': '',
            'Height': '',
            'LastNGames': 0,
            'LeagueID': '00',
            'Location': '',
            'MeasureType': 'Base',
            'Month': 0,
            'OpponentTeamID': 0,
            'Outcome': '',
            'PORound': 0,
            'PaceAdjust': 'N',
            'PerMode': 'PerGame',
            'Period': 0,
            'PlayerExperience': '',
            'PlayerPosition': '',
            'PlusMinus': 'N',
            'Rank': 'N',
            'Season': '2025-26',
            'SeasonSegment': '',
            'SeasonType': 'Regular Season',
            'ShotClockRange': '',
            'StarterBench': '',
            'TeamID': 0,
            'TwoWay': 0,
            'VsConference': '',
            'VsDivision': '',
            'Weight': ''
        }
        headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive',
            'Host': 'stats.nba.com',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'x-nba-stats-origin': 'stats',
            'x-nba-stats-token': 'true',
            'Referer': 'https://www.nba.com/'
        }
        response = requests.get(url, params=params, headers=headers, timeout=30)
        if response.status_code == 200:
            data = response.json()
            headers_list = data['resultSets'][0]['headers']
            rows = data['resultSets'][0]['rowSet']
            df = pd.DataFrame(rows, columns=headers_list)
            print(f"Successfully retrieved comprehensive stats for {len(df)} players")
            return df
        else:
            print(f"Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error fetching comprehensive stats: {e}")
        return None

def main():
    print("Method 1: All NBA players (league leaders without limit)")
    all_players_df = get_all_nba_players()
    print("\n" + "="*60)
    print("Method 2: All active players (player index)")
    active_players_df = get_all_active_players()
    print("\n" + "="*60)
    print("Method 3: Comprehensive player stats")
    comprehensive_stats_df = get_comprehensive_player_stats()

    if 'POSITION' in active_players_df.columns:
        merged_df = comprehensive_stats_df.merge(
            active_players_df[['PERSON_ID', 'POSITION']],
            left_on='PLAYER_ID',
            right_on='PERSON_ID',
            how='left'
        )
    else:
        merged_df = comprehensive_stats_df

    features = ['FG_PCT', 'FT_PCT', 'FG3M', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'TOV']
    pca_data = merged_df[features + ['PLAYER_NAME', 'POSITION', 'TEAM_ABBREVIATION']].dropna()
    pca_data['FG_PCT'] = pd.to_numeric(pca_data['FG_PCT'], errors='coerce')
    pca_data['FT_PCT'] = pd.to_numeric(pca_data['FT_PCT'], errors='coerce')
    pca_data = pca_data.dropna()
    X = pca_data[features].copy()
    X['TOV'] = -X['TOV']
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    pca_data['PC1'] = X_pca[:, 0]
    pca_data['PC2'] = X_pca[:, 1]
    print(f"PCA Explained Variance Ratio: PC1={pca.explained_variance_ratio_[0]:.3f}, PC2={pca.explained_variance_ratio_[1]:.3f}")
    print(f"Total Explained Variance: {sum(pca.explained_variance_ratio_):.3f}")
    feature_contributions = pd.DataFrame(
        pca.components_.T,
        columns=['PC1', 'PC2'],
        index=features
    )
    print("\nFeature Contributions to Principal Components:")
    print(feature_contributions.round(3))
    position_color_map = {
        'G': "#FC2626",
        'F': "#2EF7EA",
        'C': "#28D3F9",
        'C-F': "#E136FF",
        'F-C': "#7E38F6",
        'G-F': "#F6A730",
        'F-G': "#39FA59",
    }
    unique_positions = pca_data['POSITION'].unique()
    for position in unique_positions:
        if position not in position_color_map:
            position_color_map[position] = "#9E9E9E"
    fig_combined = go.Figure()
    for position in unique_positions:
        if pd.isna(position):
            position = 'Unknown'
        position_data = pca_data[pca_data['POSITION'] == position]
        fig_combined.add_trace(go.Scatter(
            x=position_data['PC1'],
            y=position_data['PC2'],
            mode='markers',
            name=position,
            text=position_data['PLAYER_NAME'] + '<br>' +
                 'Team: ' + position_data['TEAM_ABBREVIATION'] + '<br>' +
                 'PTS: ' + position_data['PTS'].astype(str) + '<br>' +
                 'REB: ' + position_data['REB'].astype(str) + '<br>' +
                 'AST: ' + position_data['AST'].astype(str),
            hovertemplate='<b>%{text}</b><br>' +
                          'PC1: %{x:.2f}<br>' +
                          'PC2: %{y:.2f}<br>' +
                          '<extra></extra>',
            marker=dict(
                size=8,
                color=position_color_map.get(position, "#9E9E9E"),
                opacity=0.8,
                line=dict(width=1, color='white')
            )
        ))
    fig_combined.update_layout(
        title=dict(
            text='NBA Players PCA Analysis - All Positions<br><sub>Based on FG%, FT%, 3PM, PTS, REB, AST, STL, BLK, TOV</sub>',
            x=0.5,
            font=dict(size=16)
        ),
        xaxis_title=f'PC1 ({pca.explained_variance_ratio_[0]:.1%} variance)',
        yaxis_title=f'PC2 ({pca.explained_variance_ratio_[1]:.1%} variance)',
        width=1000,
        height=700,
        hovermode='closest',
        template='plotly_white',
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=1.01
        )
    )
    fig_combined.show()
    fig_biplot = go.Figure()
    for position in unique_positions:
        if pd.isna(position):
            position = 'Unknown'
        position_data = pca_data[pca_data['POSITION'] == position]
        fig_biplot.add_trace(go.Scatter(
            x=position_data['PC1'],
            y=position_data['PC2'],
            mode='markers',
            name=position,
            text=position_data['PLAYER_NAME'],
            hovertemplate='<b>%{text}</b><br>' +
                          'Position: ' + position + '<br>' +
                          'PC1: %{x:.2f}<br>' +
                          'PC2: %{y:.2f}<br>' +
                          '<extra></extra>',
            marker=dict(
                size=6,
                color=position_color_map.get(position, "#9E9E9E"),
                opacity=0.7
            )
        ))
    scale_factor = 3
    for i, feature in enumerate(features):
        fig_biplot.add_trace(go.Scatter(
            x=[0, pca.components_[0, i] * scale_factor],
            y=[0, pca.components_[1, i] * scale_factor],
            mode='lines+text',
            name=f'Vector: {feature}',
            text=['', feature],
            textposition="top center",
            line=dict(color='blue', width=2),
            showlegend=False,
            hovertemplate=f'<b>{feature}</b><br>' +
                          f'PC1 loading: {pca.components_[0, i]:.3f}<br>' +
                          f'PC2 loading: {pca.components_[1, i]:.3f}<br>' +
                          '<extra></extra>'
        ))
    fig_biplot.update_layout(
        title='PCA Biplot - Players and Feature Vectors<br><sub>Red arrows show how each stat contributes to the principal components</sub>',
        xaxis_title=f'PC1 ({pca.explained_variance_ratio_[0]:.1%} variance)',
        yaxis_title=f'PC2 ({pca.explained_variance_ratio_[1]:.1%} variance)',
        width=1000,
        height=700,
        template='plotly_white'
    )
    fig_biplot.show()
    def create_heatmap_html(df, title="TOP 150 PLAYERS BY PC1"):
        heatmap_cols = ['PC1', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'TOV', 'FG3M', 'FG_PCT', 'FT_PCT']
        styled_df = df.copy()
        def get_color(value, min_val, max_val, colormap='RdYlGn'):
            if pd.isna(value):
                return 'background-color: #f0f0f0'
            norm_val = (value - min_val) / (max_val - min_val) if max_val != min_val else 0.5
            cmap = cm.get_cmap(colormap)
            rgba = cmap(norm_val)
            hex_color = mcolors.rgb2hex(rgba[:3])
            r, g, b = mcolors.hex2color(hex_color)
            brightness = (r * 299 + g * 587 + b * 114) / 1000
            text_color = 'white' if brightness < 0.5 else 'black'
            return f'background-color: {hex_color}; color: {text_color}; font-weight: bold'
        html = f"""
        <div style=\"max-height:800px; overflow-y: auto; border: 1px solid #ddd; border-radius: 8px;\">
            <h3 style=\"text-align: center; color: #333; margin-top: 0; padding: 15px; background: linear-gradient(90deg, #4CAF50, #2196F3); color: white; border-radius: 8px 8px 0 0;\">
                {title}
            </h3>
            <table style=\"width: 100%; border-collapse: collapse; font-family: Arial, sans-serif; font-size: 11px;\">
                <thead style=\"position: sticky; top: 0; background-color: #f8f9fa; z-index: 10;\">
                    <tr style=\"background-color: #2c3e50; color: white;\">
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">Rank</th>
                        <th style=\"padding: 10px 6px; text-align: left; border: 1px solid #ddd; font-weight: bold; min-width: 140px;\">Player</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">Pos</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">Team</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">PC1</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">PTS</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">REB</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">AST</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">STL</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">BLK</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">TOV</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">3PM</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">FG%</th>
                        <th style=\"padding: 10px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold;\">FT%</th>
                    </tr>
                </thead>
                <tbody>
        """
        ranges = {}
        for col in heatmap_cols:
            ranges[col] = (df[col].min(), df[col].max())
        for idx, (_, row) in enumerate(df.iterrows(), 1):
            row_bg = "#f8f9fa" if idx % 2 == 0 else "white"
            html += f'<tr style="background-color: {row_bg};">'
            html += f'<td style="padding: 8px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold; color: #2c3e50;">{idx}</td>'
            html += f'<td style="padding: 8px 6px; text-align: left; border: 1px solid #ddd; font-weight: bold; color: #2c3e50;">{row["PLAYER_NAME"]}</td>'
            position_color = position_color_map.get(row['POSITION'], '#9E9E9E')
            html += f'<td style="padding: 8px 6px; text-align: center; border: 1px solid #ddd; background-color: {position_color}; color: white; font-weight: bold; border-radius: 4px;">{row["POSITION"]}</td>'
            html += f'<td style="padding: 8px 6px; text-align: center; border: 1px solid #ddd; font-weight: bold; color: #2c3e50;">{row["TEAM_ABBREVIATION"]}</td>'
            for col in heatmap_cols:
                value = row[col]
                min_val, max_val = ranges[col]
                if col == 'TOV':
                    colormap = 'RdYlGn_r'
                elif col in ['PC1', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'FG3M']:
                    colormap = 'RdYlGn'
                else:
                    colormap = 'RdYlGn'
                style = get_color(value, min_val, max_val, colormap)
                if col in ['PC1', 'FG_PCT', 'FT_PCT']:
                    formatted_value = f"{value:.3f}"
                elif col == 'TOV':
                    original_tov = -value
                    formatted_value = f"{original_tov:.1f}"
                else:
                    formatted_value = f"{value:.1f}"
                html += f'<td style="padding: 8px 6px; text-align: center; border: 1px solid #ddd; {style}">{formatted_value}</td>'
            html += '</tr>'
        html += """
                </tbody>
            </table>
        </div>
        """
        return html
    top_150_pc1 = pca_data.nlargest(150, 'PC1')[['PLAYER_NAME', 'POSITION', 'TEAM_ABBREVIATION', 'PC1', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'TOV', 'FG3M', 'FG_PCT', 'FT_PCT']]
    html_output = create_heatmap_html(top_150_pc1, "TOP 150 PLAYERS BY PC1 - COMPLETE HEATMAP VIEW")
    try:
        from IPython.display import display, HTML
        display(HTML(html_output))
    except ImportError:
        print("HTML output only available in Jupyter Notebook.")

if __name__ == "__main__":
    main()
