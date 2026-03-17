
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parents[1]
cluster_summary = pd.read_csv(base / 'data' / 'cluster_summary.csv')
country_summary = pd.read_csv(base / 'data' / 'country_summary.csv')
strategy_options = pd.read_csv(base / 'data' / 'strategy_options_scoring.csv')

plt.figure(figsize=(7,4))
plt.bar(cluster_summary['positioning_cluster'], cluster_summary['organisations'])
plt.title('Competitor Count by Positioning Cluster')
plt.ylabel('Organisations')
plt.xticks(rotation=25, ha='right')
plt.tight_layout()
plt.savefig(base / 'assets' / '01_competitor_clusters.png', dpi=160)
plt.close()

plt.figure(figsize=(7,4))
plt.bar(country_summary['country'], country_summary['organisations'])
plt.title('Competitor Count by Country')
plt.ylabel('Organisations')
plt.xticks(rotation=25, ha='right')
plt.tight_layout()
plt.savefig(base / 'assets' / '02_competitors_by_country.png', dpi=160)
plt.close()

plt.figure(figsize=(7,4))
plt.bar(strategy_options['option_name'], strategy_options['fit_for_hungary_score'])
plt.title('Strategy Options: Fit for Hungary')
plt.ylabel('Fit score')
plt.xticks(rotation=25, ha='right')
plt.tight_layout()
plt.savefig(base / 'assets' / '03_strategy_fit_scores.png', dpi=160)
plt.close()

print('Charts regenerated.')
