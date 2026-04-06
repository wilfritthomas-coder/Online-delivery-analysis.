"""
Online Delivery Analysis
========================
Task: Determine the percentage of restaurants offering online delivery
      and compare average ratings between delivery and non-delivery restaurants.
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')

# ── Style ──────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.titlesize': 14,
    'axes.titleweight': 'bold',
    'axes.labelsize': 12,
    'figure.dpi': 150,
})

PALETTE = {'Yes': '#2D6A4F', 'No': '#B7E4C7'}
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'outputs')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── 1. Load Data ───────────────────────────────────────────────────────────────
print("=" * 60)
print("  ONLINE DELIVERY ANALYSIS — FULL REPORT")
print("=" * 60)

df = pd.read_csv(os.path.join(os.path.dirname(__file__), 'dataset.csv'))
print(f"\n[DATA] Dataset loaded: {df.shape[0]:,} restaurants × {df.shape[1]} columns")

# ── 2. Delivery Percentage ─────────────────────────────────────────────────────
counts   = df['Has Online delivery'].value_counts()
total    = len(df)
yes_cnt  = counts.get('Yes', 0)
no_cnt   = counts.get('No',  0)
yes_pct  = yes_cnt / total * 100
no_pct   = no_cnt  / total * 100

print("\n── Section 1: Online Delivery Distribution ──────────────────")
print(f"  Total Restaurants          : {total:,}")
print(f"  With Online Delivery (Yes) : {yes_cnt:,}  ({yes_pct:.2f}%)")
print(f"  Without Online Delivery    : {no_cnt:,}  ({no_pct:.2f}%)")

# ── 3. Rating Comparison ───────────────────────────────────────────────────────
rating_stats = df.groupby('Has Online delivery')['Aggregate rating'].agg(
    Count='count', Mean='mean', Median='median', Std='std', Min='min', Max='max'
).round(3)

print("\n── Section 2: Rating Statistics by Delivery Status ──────────")
print(rating_stats.to_string())

avg_yes = rating_stats.loc['Yes', 'Mean']
avg_no  = rating_stats.loc['No',  'Mean']
diff    = avg_yes - avg_no
print(f"\n  Average Rating (With Delivery)    : {avg_yes:.3f}")
print(f"  Average Rating (Without Delivery) : {avg_no:.3f}")
print(f"  Difference                        : +{diff:.3f} (delivery restaurants rated higher)")

# ── 4. Rating Band Distribution ────────────────────────────────────────────────
bins   = [0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0]
labels = ['< 2.0', '2.0–3.0', '3.0–3.5', '3.5–4.0', '4.0–4.5', '4.5–5.0']
df['Rating Band'] = pd.cut(df['Aggregate rating'], bins=bins, labels=labels, include_lowest=True)

band_dist = (
    df.groupby(['Has Online delivery', 'Rating Band'], observed=True)
      .size()
      .reset_index(name='Count')
)
band_pivot = band_dist.pivot(index='Rating Band', columns='Has Online delivery', values='Count').fillna(0)

print("\n── Section 3: Rating Band Distribution ──────────────────────")
print(band_pivot.to_string())

# ── 5. FIGURE 1 — Pie + Bar side by side ──────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Online Delivery Analysis — Restaurant Dataset', fontsize=16, fontweight='bold', y=1.02)

# Pie chart
pie_colors = ['#2D6A4F', '#D8F3DC']
wedges, texts, autotexts = axes[0].pie(
    [yes_pct, no_pct],
    labels=['With Delivery', 'Without Delivery'],
    autopct='%1.1f%%',
    colors=pie_colors,
    startangle=140,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2},
    textprops={'fontsize': 11}
)
for at in autotexts:
    at.set_fontweight('bold')
    at.set_fontsize(12)
axes[0].set_title('Proportion of Restaurants\nOffering Online Delivery', pad=12)

# Bar chart — avg ratings
categories  = ['Without Delivery', 'With Delivery']
avg_ratings = [avg_no, avg_yes]
bar_colors  = ['#B7E4C7', '#2D6A4F']
bars = axes[1].bar(categories, avg_ratings, color=bar_colors,
                   width=0.45, edgecolor='white', linewidth=1.5)
for bar, val in zip(bars, avg_ratings):
    axes[1].text(bar.get_x() + bar.get_width() / 2,
                 bar.get_height() + 0.04,
                 f'{val:.2f}', ha='center', va='bottom',
                 fontweight='bold', fontsize=13)
axes[1].set_ylim(0, 5.2)
axes[1].set_ylabel('Average Aggregate Rating', labelpad=8)
axes[1].set_title('Average Rating Comparison\nDelivery vs. No Delivery', pad=12)
axes[1].axhline(avg_yes, color='#2D6A4F', linestyle='--', linewidth=1, alpha=0.4)

plt.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, 'figure1_overview.png'), bbox_inches='tight')
plt.close()
print("\n[SAVED] outputs/figure1_overview.png")

# ── 6. FIGURE 2 — KDE Rating Distribution ─────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
for grp, color, label in [
    ('Yes', '#2D6A4F', 'With Online Delivery'),
    ('No',  '#95D5B2', 'Without Online Delivery'),
]:
    subset = df[df['Has Online delivery'] == grp]['Aggregate rating']
    subset = subset[subset > 0]
    sns.kdeplot(subset, ax=ax, color=color, fill=True, alpha=0.35,
                linewidth=2.2, label=label)
    ax.axvline(subset.mean(), color=color, linestyle='--', linewidth=1.5,
               label=f'Mean ({label.split()[0]}): {subset.mean():.2f}')

ax.set_xlabel('Aggregate Rating', fontsize=12)
ax.set_ylabel('Density', fontsize=12)
ax.set_title('Rating Distribution — With vs. Without Online Delivery', fontsize=14, fontweight='bold')
ax.legend(fontsize=10)
ax.set_xlim(0, 5)
plt.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, 'figure2_kde_distribution.png'), bbox_inches='tight')
plt.close()
print("[SAVED] outputs/figure2_kde_distribution.png")

# ── 7. FIGURE 3 — Rating Band Grouped Bar ─────────────────────────────────────
fig, ax = plt.subplots(figsize=(11, 5))
band_pivot.plot(kind='bar', ax=ax, color=['#B7E4C7', '#2D6A4F'],
                edgecolor='white', linewidth=1, width=0.65)
ax.set_xlabel('Rating Band', fontsize=12)
ax.set_ylabel('Number of Restaurants', fontsize=12)
ax.set_title('Rating Band Distribution — Delivery vs. No Delivery', fontsize=14, fontweight='bold')
ax.tick_params(axis='x', rotation=0)
ax.legend(title='Online Delivery', labels=['No Delivery', 'With Delivery'],
          fontsize=10, title_fontsize=10)
plt.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, 'figure3_rating_bands.png'), bbox_inches='tight')
plt.close()
print("[SAVED] outputs/figure3_rating_bands.png")

# ── 8. FIGURE 4 — Box Plot ────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
plot_df = df[df['Aggregate rating'] > 0].copy()
plot_df['Delivery Status'] = plot_df['Has Online delivery'].map(
    {'Yes': 'With Delivery', 'No': 'Without Delivery'})
sns.boxplot(data=plot_df, x='Delivery Status', y='Aggregate rating',
            palette={'With Delivery': '#2D6A4F', 'Without Delivery': '#B7E4C7'},
            width=0.4, linewidth=1.5, ax=ax)
ax.set_title('Rating Spread — Delivery vs. No Delivery', fontsize=14, fontweight='bold')
ax.set_xlabel('')
ax.set_ylabel('Aggregate Rating', fontsize=12)
ax.set_ylim(0, 5.5)
plt.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, 'figure4_boxplot.png'), bbox_inches='tight')
plt.close()
print("[SAVED] outputs/figure4_boxplot.png")

# ── 9. Summary ────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  ANALYSIS COMPLETE — KEY FINDINGS")
print("=" * 60)
print(f"""
  1. DELIVERY COVERAGE
     • {yes_pct:.1f}% of restaurants ({yes_cnt:,}) offer online delivery.
     • {no_pct:.1f}% of restaurants ({no_cnt:,}) do not offer online delivery.

  2. RATING ADVANTAGE
     • Restaurants WITH delivery average {avg_yes:.2f} / 5.0
     • Restaurants WITHOUT delivery average {avg_no:.2f} / 5.0
     • Delivery restaurants are rated {diff:.2f} points higher on average.

  3. INTERPRETATION
     • The positive rating gap may reflect higher operational standards,
       greater customer engagement, or selection bias (better-rated venues
       are more likely to invest in delivery infrastructure).

  4. OUTPUTS
     • 4 publication-ready charts saved to outputs/
""")
print("=" * 60)
