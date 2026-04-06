# Online Delivery Analysis

## Overview

This project investigates the online delivery landscape across a restaurant industry dataset comprising **9,551 restaurant records**. The analysis addresses two focused objectives:

1. **Delivery Coverage** — What percentage of restaurants offer online delivery?
2. **Rating Comparison** — Do restaurants that offer online delivery receive higher customer ratings than those that do not?

---

## Project Structure

```
online_delivery_analysis/
│
├── Online_Delivery_Analysis.ipynb   # Jupyter Notebook (primary analysis)
├── analysis.py                      # Standalone Python script (same analysis)
├── dataset.csv                      # Source dataset (9,551 × 21 columns)
│
├── outputs/
│   ├── figure1_overview.png         # Pie chart + Bar chart comparison
│   ├── figure2_kde_distribution.png # KDE rating distribution curves
│   ├── figure3_rating_bands.png     # Grouped bar chart by rating band
│   └── figure4_boxplot.png          # Box plot of rating spread
│
├── README.md                        # This file
└── TASK_EXPLANATION.txt             # Plain-English task explanation
```

---

## Key Findings

| Metric | Value |
|---|---|
| Total Restaurants | 9,551 |
| With Online Delivery | 2,451 (25.66%) |
| Without Online Delivery | 7,100 (74.34%) |
| Avg Rating — With Delivery | 3.25 / 5.0 |
| Avg Rating — Without Delivery | 2.46 / 5.0 |
| Rating Difference | +0.78 points (delivery restaurants rated higher) |

---

## How to Run

### Option A — Jupyter Notebook
```bash
jupyter notebook Online_Delivery_Analysis.ipynb
```
Run all cells top to bottom. Charts are saved automatically to `outputs/`.

### Option B — Python Script
```bash
python analysis.py
```
Prints a full report to the terminal and saves all charts to `outputs/`.

---

## Requirements

```
pandas
matplotlib
seaborn
```

Install via:
```bash
pip install pandas matplotlib seaborn
```

---

## Visualisations Produced

| Figure | Description |
|---|---|
| `figure1_overview.png` | Side-by-side: Pie chart (delivery share) + Bar chart (avg ratings) |
| `figure2_kde_distribution.png` | Kernel density estimate of rating distributions for both groups |
| `figure3_rating_bands.png` | Grouped bar chart showing count of restaurants in each rating band |
| `figure4_boxplot.png` | Box plot illustrating rating spread and quartile ranges |

---

## Interpretation

The data reveals a **clear positive association** between online delivery capability and customer ratings. Delivery restaurants average **3.25 stars** compared to **2.46 stars** for non-delivery restaurants — a gap of **0.78 points**. This may reflect:

- Higher service standards among digitally integrated venues
- Greater customer touchpoints leading to more feedback
- Selection bias: higher-rated, more established restaurants are more likely to have invested in delivery infrastructure

---

*Analysis conducted as part of an internship data analytics task.*
