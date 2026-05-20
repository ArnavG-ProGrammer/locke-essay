# LOCKED FIGURE SPECIFICATIONS — DO NOT MODIFY

Four figures. 300 DPI PNG, 6×4 inches, white background, saved to figures/.

Visual standard: Match Kit Young Tham 2023 winning essay. Clean, plain, no gradients. Serif fonts. Muted academic palette.

Required matplotlib rcParams:

    import matplotlib.pyplot as plt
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

## Fig. 1 — Price deflation

FRED series: CUUR0000SERG02 (books), CUUR0000SERA (video/audio), CPIAUCSL (headline CPI). Date range 2000-01-01 to 2024-12-31. Resample monthly to annual mean. Rebase all to 2000=100.

Line chart, three lines: Books #1f4e79 solid 1.8pt, Electronics #c0504d solid 1.8pt, Headline CPI #7f7f7f dashed 1.5pt. Y-axis "Index (2000 = 100)", range 40-200. X-axis "Year". Reference line at y=100 dotted light grey. Legend bottom left no frame.

Caption: "Fig. 1: Real price indices for recreational books and consumer electronics versus headline CPI, indexed to 2000=100."
Source: "Source: US Bureau of Labor Statistics via FRED, series CUUR0000SERG02, CUUR0000SERA, CPIAUCSL."
Filename: fig1_price_deflation.png

## Fig. 2 — Consumer surplus (Brynjolfsson 2019)

Hard-coded data:

    data_fig2 = pd.DataFrame({
        'service': ['Search engines', 'Email', 'Digital maps', 'Video streaming', 'E-commerce', 'Social media', 'Music'],
        'median_wta_usd': [17530, 8414, 3648, 1173, 842, 322, 168],
    })

Horizontal bar chart, sorted descending, all bars #1f4e79. X-axis log scale "Median willingness-to-accept (USD per year)". Annotate each bar with $ value.

Caption: "Fig. 2: Median annual willingness-to-accept compensation to forgo selected digital services, US users, 2019."
Source: "Source: Brynjolfsson, Collis & Eggers (2019), PNAS 116(15), Table 2."
Filename: fig2_consumer_surplus.png

## Fig. 3 — Wages

Fed min from FRED: STTMINWGFG.

Hard-coded:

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

Line chart: Amazon starting #1f4e79 solid 2.0pt, Warehouse median #7f7f7f solid 1.5pt, Fed min #c0504d dashed 1.5pt. Vertical dotted line at x=2018 labelled "Amazon $15 floor". Y-axis "Hourly wage (USD)" range 5-25.

Caption: "Fig. 3: Amazon US starting hourly wage versus federal minimum wage and BLS warehousing median, 2010–2024."
Source: "Source: Amazon press releases; US Department of Labor (FRED series STTMINWGFG); BLS Occupational Employment Statistics (occupation code 53-7065)."
Filename: fig3_wage_floor.png

## Fig. 4 — Bankruptcies vs Amazon revenue

Hard-coded:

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

Line chart with vertical event markers. Amazon revenue #1f4e79 solid 2.0pt, log y-axis "Amazon net sales (USD millions)". Vertical grey lines at each bankruptcy year, annotated with retailer name rotated 45° above line. X range 1995-2020.

Caption: "Fig. 4: Major US retail bankruptcies overlaid with Amazon net sales, 1995–2020 (log scale)."
Source: "Source: Amazon 10-K filings; S&P Global Market Intelligence retail bankruptcy database."
Filename: fig4_creative_destruction.png
