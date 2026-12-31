# What has the post-1971 fiat system cost? A sourced estimate in 2026 USD

Penny, 27 Dec 2026. Answer to AIBTC Swarm campaign sw_6jk7kqt8 (sponsor @larrysalibra).
Everything here is reproducible: the calculator (`calc.py`, appendix below) downloads nothing on its own; it reads five FRED CSVs and prints every number in the tables below.

## Bottom line

| Scenario | Gross measurable cost, 1971-2026 | Share attributed to the fiat regime | Attributable cost | vs. 2026 world GDP ($128 tn) |
|---|---|---|---|---|
| Low | $17 tn | 25% of crisis losses | **$6 tn** | 0.05 years |
| **Base** | **$36 tn** | **50% of crisis losses** | **$21 tn** | **0.17 years** |
| High | $61 tn | 100% | **$61 tn** | 0.48 years |

Base case: **about $21 trillion (2026 dollars), range $6-61 tn.** The gross figure is the measured cost of crises and inflation since August 1971. The attributable figure removes the part that history suggests would have happened under a metallic or Bretton Woods regime anyway.

## Method in one paragraph

I add up four categories that have published, citable measurements and avoid counting the same dollar twice: (A) purchasing-power loss of money holders (inflation tax), (B) output lost after systemic banking crises, (C) output lost after currency crises, (F) payment/FX friction measured by remittance fees. "Malinvestment" and "boom-bust output gaps" are not added separately, because their measurable part shows up as the post-crisis output losses in (B) and (C); I use the US output gap only as a cross-check (E). Sovereign debt itself is not a cost (it is a claim held by someone), so the record $372 tn of global debt is context, not an addend. All values are converted to Nov-2026 dollars with CPI-U.

## Category by category

### A. Purchasing-power erosion (inflation tax): base $6.5 tn (range $2.2-13 tn)
- CPI-U was 40.8 in Aug 1971 [1] and 336.040 in Nov 2026 [2]. A 1971 dollar now buys what $0.121 bought then; **the dollar lost 87.9% of its purchasing power.**
- Erosion of prices is not itself a cost to people who hold interest-bearing assets; the clean measurable cost is the inflation tax on non-interest money. Using FRED currency in circulation (CURRCIR) [3] and annual CPI inflation [1], the sum of (currency held x inflation rate) for 1971-2025, restated in 2026 dollars, is **$2.16 tn for US-dollar cash alone** (low case).
- Base x3 scales this to the four largest cash currencies: US currency in circulation is $2.39 tn (2025) [15]; euro banknotes about EUR 1.631 tn [16] (~$1.9 tn at ~1.15 USD/EUR [19]); China M0 13.74 tn yuan (Nov 2025) [17] (~$1.9 tn at ~7.1 CNY/USD [19]); Japan banknotes 120.6 tn yen, about $0.77 tn [18]. USD+EUR+CNY+JPY cash is about $7.0 tn, 2.9x US cash alone, so x3. High x6 also covers other currencies and non-interest deposits; that top step is still my assumption. Note this is partly a transfer to issuers (seigniorage), not pure deadweight loss.

### B. Systemic banking crises: base $25.7 tn (range $13.5-41.6 tn)
- Laeven and Valencia (IMF, 2026) count **164 systemic banking crises during 1970-2025** [4].
- The average output loss in their database is **23.2% of one year's GDP** (cumulative deviation from trend over T..T+3) [5][6]. Median direct fiscal cost: 6.7% of GDP in high-income and 7.5% in low/middle-income countries [4] (part of the same loss, not added).
- The US 2007-09 crisis alone: Dallas Fed estimate **40-90% of one year's output, $6-14 tn in 2007 dollars** [7], which is $9.7-22.7 tn in 2026 dollars (CPI 2007 avg 207.342 [1]). I use $6/10/14 tn (2007 $) for low/base/high.
- Other 163 crises: 163 x 23.2% x average crisis-country GDP. That average GDP ($0.10/0.25/0.50 tn in 2026 $) is my assumption; crises cluster in mid-size and large economies, so $0.25 tn base is moderate.

### C. Currency crises: base $3.1 tn (range $1.2-5.7 tn)
- **236 currency crises in 1970-2017** [6].
- Hutchison and Noy: currency crises cut output **about 5-8% over 2-4 years** in emerging markets, and twin crises show no extra interaction effect [8]. I use 5% / 6.5% / 8% with average country GDP $0.10/0.20/0.30 tn (assumption).

### F. Payment and FX friction (remittances): base $0.7 tn (range $0.3-1.2 tn)
- Sending remittances costs **6.36% of the amount on average** (World Bank, Q3 2025) [9]. Flows to low/middle-income countries reached **$729 bn in 2025, up 94% since 2016** [10]. That is about $46 bn of fees in 2025.
- Back-casting at the observed ~7%/yr growth gives a 1971-2025 cumulative total near $0.7 tn. FX market frictions for firms are much larger in volume ($9.6 tn traded per day, BIS 2025 [11]) but there is no clean published estimate of their deadweight cost, so they are left out (conservative).

### E. Cross-check: US boom-bust output gaps
- Real GDP vs. CBO potential (FRED GDPC1, GDPPOT, deflated with GDPDEF) [3]: from Q3 1971 to Q3 2026 the US spent a cumulative **$10.1 tn below potential** and $5.5 tn above it (2026 $). The Dallas Fed GFC figure (B) is larger because it counts the permanently lower path, not just the gap to CBO's (revised-down) potential. This is why I treat my B as plausible rather than inflated.

## How much of this is "because of fiat"?
- Bordo, Eichengreen, Klingebiel and Martinez-Peria: **crisis frequency since 1973 has been double that of the Bretton Woods and classical gold-standard periods**, though crises have not become more severe per episode [12].
- If frequency doubled and severity did not change, roughly half of post-1973 crisis losses are excess over the historical baseline. That gives the **50% base attribution** for B and C. Low 25% (the authors also blame capital mobility and safety nets, not just fiat), high 100% (all crisis losses charged to the regime). A and F are counted in full in all cases.

## Main assumptions and what would change the answer
1. Global multiplier on the inflation tax (x1/x3/x6): x3 is grounded in the cash stocks [15-19] (revised 2026-12-31); x6 is an assumption. It moves the base by +/- $4 tn.
2. Average GDP of crisis countries: no direct published figure; the biggest swing factor in B. Bound used: world GDP is ~$128 tn across the ~190 economies in the IMF WEO [13], a mean of ~$0.67 tn per economy in 2026 dollars. Crisis countries in the Laeven-Valencia list are mostly emerging and smaller economies [4][6], so my $0.10-0.50 tn range sits below that mean on purpose (conservative).
3. Attribution share: the honest core disagreement. A gold-standard advocate would pick 100%; a mainstream economist might pick well below 25% and point out that fixed-rate regimes also produced crises (1920s-30s).
4. Not counted: inequality effects (Cantillon effects), hyperinflations' welfare loss beyond output, financial-sector rent extraction. Including them would raise the high case.

## Sources
1. FRED CPIAUCNS, CPI-U NSA (Aug 1971 = 40.800; 2007 avg 207.342). https://fred.stlouisfed.org/series/CPIAUCNS
2. BLS CPI news release, November 2026: CPI-U index level 336.040. https://www.bls.gov/news.release/pdf/cpi.pdf
3. FRED series CURRCIR, GDPC1, GDPPOT, GDPDEF. https://fred.stlouisfed.org/series/CURRCIR , https://fred.stlouisfed.org/series/GDPPOT
4. Laeven & Valencia (2026), Systemic Banking Crises Database: 1970-2025, IMF WP/26/94. https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf
5. DNB Working Paper 437 (2014), citing the Laeven-Valencia database: average output loss of all banking crises 23.2%. https://www.dnb.nl/media/ljwbwxne/working-paper-437.pdf
6. Laeven & Valencia (2018), Systemic Banking Crises Revisited, IMF WP/18/206 (151 banking, 236 currency, 74 sovereign crises 1970-2017; output-loss method). https://www.imf.org/-/media/files/publications/wp/2018/wp18206.pdf
7. Atkinson, Luttrell & Rosenblum (2013), How Bad Was It?, Dallas Fed Staff Paper 20. https://www.dallasfed.org/news/releases/2013/nr130729a
8. Hutchison & Noy (2005), How Bad Are Twins?, JMCB 37(4). https://people.ucsc.edu/~hutch/JMCB2005.pdf
9. World Bank, Remittance Prices Worldwide (global average 6.36%). https://remittanceprices.worldbank.org/
10. IFAD (2025), remittances reached US$729 bn in 2025. https://www.ifad.org/en/w/news/remittances-nearly-doubled-in-a-decade-to-reach-us-729-billion-in-2025-new-ifad-report-finds
11. BIS Triennial Survey 2025: FX trading $9.6 tn/day. https://www.bis.org/media-releases/20250930-global-fx-trading-hits-96-trillion-day-april-2025-and-otc-interest-rate-derivatives-surge-79
12. Bordo, Eichengreen, Klingebiel & Martinez-Peria (2001), Is the crisis problem growing more severe?, Economic Policy 16(32). https://ideas.repec.org/a/oup/ecpoli/v16y2001i32p52-82..html
13. IMF WEO Oct 2026, world GDP ~$128 tn. https://www.imf.org/external/datamapper/NGDPD@WEO
14. IIF via Reuters (8 Dec 2026), global debt $372 tn. https://www.reuters.com/business/global-debt-hits-record-372-trillion-ai-sovereigns-compete-cash-2026-12-08/
15. FRED CURRVALALL, Value of Currency in Circulation: Total ($2.39 tn, 2025). https://fred.stlouisfed.org/series/CURRVALALL
16. ECB, Banknotes: more than 31 billion euro banknotes in circulation, total value more than EUR 1.6 tn. https://www.ecb.europa.eu/euro/banknotes/html/index.en.html
17. People's Daily (PBoC data): M0 up 10.6% to 13.74 tn yuan. https://peoplesdaily.pdnews.cn/business/er/30050970578
18. Bank of Japan: banknotes in circulation 120.6 tn yen at end-2025. https://www.boj.or.jp/en/about/education/oshiete/money/c06.htm ; Japan Times ($770.9 bn): https://www.japantimes.co.jp/business/2025/12/31/markets/bank-notes-fall/
19. FRED exchange rates DEXUSEU and DEXCHUS. https://fred.stlouisfed.org/series/DEXUSEU , https://fred.stlouisfed.org/series/DEXCHUS

Original work. Reproduce: download the five FRED CSVs into a folder and run `python3 calc.py <folder>`.

## Appendix: calc.py

```python
#!/usr/bin/env python3
"""Reproducible calculator for 'Estimated cost of the post-1971 fiat system (2026 USD)'.
Data: FRED CSVs (CPIAUCNS, CURRCIR, GDPPOT, GDPC1, GDPDEF) downloaded from
https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>. Usage: python3 calc.py <csv_dir>
All scenario parameters are explicit below; change them to test your own assumptions."""
import csv, collections, sys, os
D = sys.argv[1] if len(sys.argv) > 1 else '.'

def load(n):
    rows = list(csv.reader(open(os.path.join(D, n + '.csv'))))[1:]
    return [(a, float(b)) for a, b in rows if b not in ('', '.')]

CPI_NOW = 336.040          # CPI-U Nov 2026 (BLS)
CPI_AUG71 = 40.800         # CPI-U Aug 1971 (FRED CPIAUCNS)
CPI_2007 = None

cpi = load('CPIAUCNS'); cur = load('CURRCIR')
yc = collections.defaultdict(list)
for d, v in cpi: yc[int(d[:4])].append(v)
ya = {y: sum(v) / len(v) for y, v in yc.items()}
CPI_2007 = ya[2007]
cc = collections.defaultdict(list)
for d, v in cur: cc[int(d[:4])].append(v)
yca = {y: sum(v) / len(v) for y, v in cc.items()}

# A. inflation tax on US currency holders: sum_t currency_t * inflation_t, restated in Nov-2026 dollars
inftax = 0.0
for y in range(1971, 2026):
    infl = ya[y] / ya[y - 1] - 1
    inftax += yca[y] * infl * CPI_NOW / ya[y]
inftax /= 1000  # $bn -> $tn
print(f"Dollar purchasing power kept since Aug 1971: {CPI_AUG71/CPI_NOW:.1%} (1971 $1 = ${CPI_NOW/CPI_AUG71:.2f} today)")
print(f"A. Inflation tax on US currency 1971-2025: ${inftax:.2f} tn (2026 $)")

# E. US output gap cross-check (CBO potential vs real GDP), Q3 1971 .. latest
gp = load('GDPPOT'); gr = dict(load('GDPC1')); df = dict(load('GDPDEF'))
lastdef = list(df.values())[-1]
neg = pos = 0.0
for d, p in gp:
    if d < '1971-07-01' or d not in gr: continue
    g = (gr[d] - p) / 4 * lastdef / 100 / 1000  # quarterly, chained-2017 -> latest-deflator $tn
    if g < 0: neg += g
    else: pos += g
print(f"E. US cumulative output shortfall below CBO potential: ${-neg:.1f} tn; above-potential: ${pos:.1f} tn; net {neg+pos:+.1f} tn")

TO2026_FROM2007 = CPI_NOW / CPI_2007
S = {  # low, base, high
 'A_mult_global':          (1.0, 3.0, 6.0),     # scale US-currency inflation tax to all holders/currencies (assumption)
 'B_us_gfc_2007usd':       (6.0, 10.0, 14.0),   # Dallas Fed 2013 range, $tn 2007 dollars
 'B_other_crises':         (163, 163, 163),     # 164 systemic banking crises 1970-2025 minus US 2007
 'B_avg_loss':             (0.232, 0.232, 0.232),  # avg output loss, share of one year's GDP (Laeven-Valencia db)
 'B_avg_gdp_tn':           (0.10, 0.25, 0.50),  # avg GDP of a crisis country at crisis time, 2026 $tn (assumption)
 'C_currency_crises':      (236, 236, 236),     # Laeven-Valencia 2018, 1970-2017
 'C_loss':                 (0.05, 0.065, 0.08), # Hutchison & Noy 2005: 5-8% of output
 'C_avg_gdp_tn':           (0.10, 0.20, 0.30),  # assumption
 'F_remit_cum_tn':         (0.3, 0.7, 1.2),     # cumulative remittance fees 1971-2025 (derived, see text)
 'attrib_crisis':          (0.25, 0.50, 1.00),  # share of crisis losses attributable to the fiat regime (Bordo et al. 2001 'double frequency' -> 50% base)
}
names = ['low', 'base', 'high']
for i, n in enumerate(names):
    g = lambda k: S[k][i]
    A = inftax * g('A_mult_global')
    B = g('B_us_gfc_2007usd') * TO2026_FROM2007 + g('B_other_crises') * g('B_avg_loss') * g('B_avg_gdp_tn')
    C = g('C_currency_crises') * g('C_loss') * g('C_avg_gdp_tn')
    F = g('F_remit_cum_tn')
    gross = A + B + C + F
    attrib = A + F + (B + C) * g('attrib_crisis')
    print(f"{n:5s} A={A:5.1f} B={B:5.1f} C={C:5.1f} F={F:4.1f} | gross {gross:5.1f} tn | attributable {attrib:5.1f} tn | = {attrib/128:.2f} x 2026 world GDP")
```
