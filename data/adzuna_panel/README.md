# WBP panel build — 2026-05-22

Built from `adzuna_deduped_patched.csv` (212,615 job postings).

Filter: NMC-registered nurses (RGN/RMN/RNLD/RSCN), high-quality salaries,
English region only (Scotland and Unknown dropped — can't merge to NHS
England trust geography).

After filter: 27,776 postings.

Cell-suppression: any cell with n<10 postings has salary stats
nullified (volume preserved). The `suppressed` flag indicates which.

Grain: region × month. Aggregate up to quarter/half-year/FY on the analysis
side via `pd.PeriodIndex(df['year_month']).asfreq('Q')` etc.

Files:
- panel_region_month.csv            — baseline (region × month)
- panel_region_month_nursetype.csv  — by registration type (RGN/RMN/RNLD/RSCN)
- panel_region_month_seniority.csv  — by band-equivalent seniority
- volume_region_month.csv           — posting volumes (labour-demand proxy)

Merge key for NHS workforce data: trust to region (via ICB or ONS lookup),
then on (region, year_month).

Sample size: 30 months x 9 regions
= 270 potential cells.
