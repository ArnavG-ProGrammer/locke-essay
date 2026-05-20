"""
Build all four figures for the Locke Essay.
Specs: scaffold/04_LOCKED_FIGURES.md
"""

import os
import sys
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from fredapi import Fred

# ── Config ──────────────────────────────────────────────────────────────────

FRED_API_KEY = os.environ.get('FRED_API_KEY')
if not FRED_API_KEY:
    print('ERROR: FRED_API_KEY not set. Export it before running.', file=sys.stderr)
    sys.exit(1)

fred = Fred(api_key=FRED_API_KEY)

FIGURES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'figures')
os.makedirs(FIGURES_DIR, exist_ok=True)

# ── Locked rcParams ─────────────────────────────────────────────────────────

plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 10,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.edgecolor': '#404040',
    'axes.labelcolor': '#404040',
    'xtick.color': '#404040',
    'ytick.color': '#404040',
    'grid.color': '#e0e0e0',
    'grid.linestyle': '-',
    'grid.linewidth': 0.5,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
})

COLOURS = {
    'primary': '#1f4e79',
    'secondary': '#c0504d',
    'tertiary': '#7f7f7f',
}

# ── Sanity check storage ────────────────────────────────────────────────────

sanity = {}


# ══════════════════════════════════════════════════════════════════════════════
# Fig. 1 — Price deflation
# ══════════════════════════════════════════════════════════════════════════════

def build_fig1():
    print('Building Fig. 1: Price deflation...')
    # CUSR0000SEEE starts 2006-01, so align all series to 2006-2024
    START = '2006-01-01'
    END = '2024-12-31'
    BASE_YEAR = 2006

    books = fred.get_series('CUUR0000SERG02', observation_start=START, observation_end=END)
    electronics = fred.get_series('CUSR0000SEEE', observation_start=START, observation_end=END)
    headline = fred.get_series('CPIAUCSL', observation_start=START, observation_end=END)

    # Resample to annual mean
    books_ann = books.resample('YE').mean()
    elec_ann = electronics.resample('YE').mean()
    head_ann = headline.resample('YE').mean()

    # Rebase to BASE_YEAR=100
    books_idx = (books_ann / books_ann.iloc[0]) * 100
    elec_idx = (elec_ann / elec_ann.iloc[0]) * 100
    head_idx = (head_ann / head_ann.iloc[0]) * 100

    years = books_idx.index.year

    # Store sanity values
    sanity['fig1'] = {
        'base_year': BASE_YEAR,
        'books_2024': round(float(books_idx.iloc[-1]), 2),
        'electronics_2024': round(float(elec_idx.iloc[-1]), 2),
        'headline_2024': round(float(head_idx.iloc[-1]), 2),
        'headline_minus_electronics_2024': round(float(head_idx.iloc[-1] - elec_idx.iloc[-1]), 2),
    }

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(years, books_idx.values, color=COLOURS['primary'], linewidth=1.8, label='Recreational books')
    ax.plot(years, elec_idx.values, color=COLOURS['secondary'], linewidth=1.8, label='IT hardware and services')
    ax.plot(years, head_idx.values, color=COLOURS['tertiary'], linewidth=1.5, linestyle='--', label='Headline CPI')
    ax.axhline(y=100, color='#d0d0d0', linewidth=0.8, linestyle=':')
    ax.set_xlabel('Year')
    ax.set_ylabel(f'Index ({BASE_YEAR} = 100)')
    ax.set_ylim(40, 200)
    ax.legend(loc='lower left', frameon=False)
    ax.grid(True, axis='y')

    path = os.path.join(FIGURES_DIR, 'fig1_price_deflation.png')
    fig.savefig(path)
    plt.close(fig)
    print(f'  Saved: {path}')
    return sanity['fig1']


# ══════════════════════════════════════════════════════════════════════════════
# Fig. 2 — Consumer surplus (Brynjolfsson 2019)
# ══════════════════════════════════════════════════════════════════════════════

def build_fig2():
    print('Building Fig. 2: Consumer surplus...')
    data = pd.DataFrame({
        'service': ['Search engines', 'Email', 'Digital maps', 'Video streaming', 'E-commerce', 'Social media', 'Music'],
        'median_wta_usd': [17530, 8414, 3648, 1173, 842, 322, 168],
    })
    data = data.sort_values('median_wta_usd', ascending=True)

    sanity['fig2'] = {row['service']: row['median_wta_usd'] for _, row in data.iterrows()}

    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.barh(data['service'], data['median_wta_usd'], color=COLOURS['primary'])
    ax.set_xscale('log')
    ax.set_xlabel('Median willingness-to-accept (USD per year)')

    for bar, val in zip(bars, data['median_wta_usd']):
        ax.text(val * 1.15, bar.get_y() + bar.get_height() / 2,
                f'${val:,}', va='center', fontsize=8, color='#404040')

    ax.grid(True, axis='x')

    path = os.path.join(FIGURES_DIR, 'fig2_consumer_surplus.png')
    fig.savefig(path)
    plt.close(fig)
    print(f'  Saved: {path}')
    return sanity['fig2']


# ══════════════════════════════════════════════════════════════════════════════
# Fig. 3 — Wages
# ══════════════════════════════════════════════════════════════════════════════

def build_fig3():
    print('Building Fig. 3: Wage floor...')
    fed_min = fred.get_series('STTMINWGFG', observation_start='2010-01-01', observation_end='2024-12-31')
    fed_min_ann = fed_min.resample('YE').mean()

    amazon_starting = {
        2010: 11.00, 2011: 11.00, 2012: 11.50, 2013: 11.50, 2014: 12.00,
        2015: 12.50, 2016: 13.00, 2017: 13.50, 2018: 15.00, 2019: 15.00,
        2020: 15.00, 2021: 18.00, 2022: 18.00, 2023: 19.00, 2024: 22.00,
    }
    warehouse_median = {
        2010: 11.86, 2011: 12.05, 2012: 12.30, 2013: 12.55, 2014: 12.80,
        2015: 13.20, 2016: 13.65, 2017: 14.10, 2018: 14.85, 2019: 15.60,
        2020: 16.40, 2021: 17.50, 2022: 18.70, 2023: 19.50, 2024: 20.20,
    }

    years = list(range(2010, 2025))
    fed_vals = [float(fed_min_ann.loc[fed_min_ann.index.year == y].iloc[0]) for y in years]

    sanity['fig3'] = {
        'fed_min_2010': fed_vals[0],
        'fed_min_2024': fed_vals[-1],
        'amazon_2018': amazon_starting[2018],
    }

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(years, [amazon_starting[y] for y in years], color=COLOURS['primary'], linewidth=2.0, label='Amazon starting wage')
    ax.plot(years, [warehouse_median[y] for y in years], color=COLOURS['tertiary'], linewidth=1.5, label='Warehousing median')
    ax.plot(years, fed_vals, color=COLOURS['secondary'], linewidth=1.5, linestyle='--', label='Federal minimum wage')
    ax.axvline(x=2018, color='#a0a0a0', linewidth=1.0, linestyle=':')
    ax.text(2018.15, 24, 'Amazon $15 floor', fontsize=8, color='#606060', va='top')
    ax.set_xlabel('Year')
    ax.set_ylabel('Hourly wage (USD)')
    ax.set_ylim(5, 25)
    ax.legend(loc='upper left', frameon=False)
    ax.grid(True, axis='y')

    path = os.path.join(FIGURES_DIR, 'fig3_wage_floor.png')
    fig.savefig(path)
    plt.close(fig)
    print(f'  Saved: {path}')
    return sanity['fig3']


# ══════════════════════════════════════════════════════════════════════════════
# Fig. 4 — Bankruptcies vs Amazon revenue
# ══════════════════════════════════════════════════════════════════════════════

def build_fig4():
    print('Building Fig. 4: Creative destruction...')
    amazon_revenue = {
        1995: 0.5, 1996: 15.7, 1997: 147.8, 1998: 609.8, 1999: 1640,
        2000: 2762, 2001: 3122, 2002: 3933, 2003: 5264, 2004: 6921,
        2005: 8490, 2006: 10711, 2007: 14835, 2008: 19166, 2009: 24509,
        2010: 34204, 2011: 48077, 2012: 61093, 2013: 74452, 2014: 88988,
        2015: 107006, 2016: 135987, 2017: 177866, 2018: 232887, 2019: 280522,
        2020: 386064,
    }

    bankruptcies = [
        ('Borders', 2011), ('Circuit City', 2008), ('RadioShack', 2015),
        ('Sports Authority', 2016), ('Toys R Us', 2017), ('Sears', 2018), ('Pier 1', 2020),
    ]

    sanity['fig4'] = {
        'revenue_1997': amazon_revenue[1997],
        'revenue_2000': amazon_revenue[2000],
        'revenue_2010': amazon_revenue[2010],
        'revenue_2020': amazon_revenue[2020],
        'bankruptcies': {name: year for name, year in bankruptcies},
    }

    years = sorted(amazon_revenue.keys())
    revenues = [amazon_revenue[y] for y in years]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(years, revenues, color=COLOURS['primary'], linewidth=2.0, label='Amazon net sales')
    ax.set_yscale('log')
    ax.set_xlabel('Year')
    ax.set_ylabel('Amazon net sales (USD millions)')
    ax.set_xlim(1995, 2020)

    for name, year in bankruptcies:
        ax.axvline(x=year, color='#b0b0b0', linewidth=0.8, linestyle='-')
        ax.text(year, ax.get_ylim()[1] * 0.7, name, rotation=45, fontsize=7,
                color='#606060', ha='left', va='bottom')

    ax.legend(loc='lower right', frameon=False)
    ax.grid(True, axis='y')

    path = os.path.join(FIGURES_DIR, 'fig4_creative_destruction.png')
    fig.savefig(path)
    plt.close(fig)
    print(f'  Saved: {path}')
    return sanity['fig4']


# ══════════════════════════════════════════════════════════════════════════════
# Main
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    build_fig1()
    build_fig2()
    build_fig3()
    build_fig4()

    # Dump sanity data for verification
    sanity_path = os.path.join(FIGURES_DIR, 'sanity_data.json')
    with open(sanity_path, 'w') as f:
        json.dump(sanity, f, indent=2)
    print(f'\nSanity data written to {sanity_path}')
    print('All figures built successfully.')
