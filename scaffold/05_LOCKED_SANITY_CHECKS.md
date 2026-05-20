# LOCKED SANITY CHECKS — DO NOT MODIFY

After data pulled and figures generated, verify EVERY check. If any fails outside tolerance, HALT and report. Do NOT adjust tolerances.

## Fig. 1 (price deflation)

Books CPI (CUUR0000SERG02): rebased 2000=100, 2024 mean should be 90-110. Direction FLAT or DOWN.
Electronics CPI (CUUR0000SERA): rebased 2000=100, 2024 mean should be 40-70. Direction DOWN.
Headline CPI (CPIAUCSL): rebased 2000=100, 2024 mean should be 175-185. Direction UP.

If headline CPI is not at least 50 points above electronics CPI by 2024, HALT.

## Fig. 2 (consumer surplus)

Verify against Brynjolfsson 2019 PNAS Table 2 (https://www.pnas.org/doi/10.1073/pnas.1815663116):
Search $17,530±$100; Email $8,414±$100; Maps $3,648±$100; Video $1,173±$100; E-commerce $842±$100; Social $322±$50; Music $168±$50.

## Fig. 3 (wages)

Federal min wage (STTMINWGFG): 2010=$7.25, 2024=$7.25.
Amazon 2018 starting wage: must be exactly $15.
If not, HALT.

## Fig. 4 (revenue and bankruptcies)

Amazon 1997: $147.8M±$5M
Amazon 2000: $2.76B±$50M
Amazon 2010: $34.2B±$500M
Amazon 2020: $386.1B±$1B

If 2020 outside $375-395B, HALT.

Bankruptcy years: Circuit City 2008, Borders 2011, RadioShack 2015, Sports Authority 2016, Toys R Us 2017, Sears 2018, Pier 1 2020.

## Word count

    sed '/^## Endnotes/,$d' drafts/ESSAY.md | wc -w

Target ≤ 2000.

## VERIFY tag count

    grep -c "\[VERIFY:" drafts/ESSAY.md

Must be 0 by Phase 6.
