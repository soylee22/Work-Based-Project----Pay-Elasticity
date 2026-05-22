"""Build WBP-ready panel from adzuna_deduped_patched.csv.

Output: region × year_month × role panel of private-sector nurse wages,
ready to merge with NHS workforce data for the nurse retention elasticity
analysis (2WFE trust × month design, aggregable to quarter/year as needed).

England-only (NHS Digital workforce data is England-only). Scotland and
Unknown-region rows are dropped at filter time.

Run on the DHSC laptop. Output is small (~tens of KB), safe to sync to the
WBP repo.

Script can live anywhere — paths to the analysis folder are absolute.
"""
from __future__ import annotations
from pathlib import Path
import pandas as pd
import numpy as np

# Hard-coded absolute paths so the script can live anywhere
ANALYSIS_DIR = Path(r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs -- exploratory analysis")
INPUT = ANALYSIS_DIR / "adzuna_deduped_patched.csv"
OUT_DIR = ANALYSIS_DIR / "wbp_panel"
OUT_DIR.mkdir(exist_ok=True)

# Cells with n < this have salary stats nullified (volume preserved)
MIN_N_PER_CELL = 10

# WBP panel is England-only. Scotland and Unknown excluded — can't merge to
# NHS England trust geography.
ENGLISH_REGIONS = {
    'East Midlands', 'East of England', 'London',
    'North East', 'North West', 'South East', 'South West',
    'West Midlands', 'Yorkshire and the Humber',
}


def load() -> pd.DataFrame:
    df = pd.read_csv(INPUT, low_memory=False)
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    df['year_month'] = df['scrape_date'].dt.to_period('M').astype(str)
    return df


def filter_for_wbp(df: pd.DataFrame) -> pd.DataFrame:
    """NMC-registered nurses, high-quality salaries, English region only."""
    return df[
        (df['is_nurse'] == True) &
        (df['salary_quality'] == 'High Quality') &
        (df['annual_salary'].notna()) &
        (df['region'].isin(ENGLISH_REGIONS)) &
        (df['nurse_type'].isin(['RGN', 'RMN', 'RNLD', 'RSCN']))
    ].copy()


def aggregate(df: pd.DataFrame, group_cols: list[str], label: str) -> pd.DataFrame:
    g = df.groupby(group_cols, dropna=False).agg(
        n_postings=('annual_salary', 'size'),
        median_salary=('annual_salary', 'median'),
        mean_salary=('annual_salary', 'mean'),
        p25_salary=('annual_salary', lambda x: x.quantile(0.25)),
        p75_salary=('annual_salary', lambda x: x.quantile(0.75)),
        sd_salary=('annual_salary', 'std'),
    ).reset_index()
    small = g['n_postings'] < MIN_N_PER_CELL
    for col in ['median_salary', 'mean_salary', 'p25_salary', 'p75_salary', 'sd_salary']:
        g.loc[small, col] = np.nan
    g['suppressed'] = small
    g['grain'] = label
    return g


def main() -> None:
    print(f"Reading from:   {INPUT}")
    print(f"Writing to:     {OUT_DIR}")
    print()
    print(f"Loading {INPUT.name}...")
    df = load()
    print(f"  rows: {len(df):,}")

    nurses = filter_for_wbp(df)
    print(f"  WBP-eligible nurses (RGN/RMN/RNLD/RSCN, hi-quality salary, English region): {len(nurses):,}")

    # Baseline: region × month
    p1 = aggregate(nurses, ['region', 'year_month'], 'region_month')
    p1.to_csv(OUT_DIR / 'panel_region_month.csv', index=False)
    print(f"  panel_region_month.csv: {len(p1)} rows")

    # By registration type (RGN / RMN / RNLD / RSCN)
    p2 = aggregate(nurses, ['region', 'year_month', 'nurse_type'], 'region_month_nursetype')
    p2.to_csv(OUT_DIR / 'panel_region_month_nursetype.csv', index=False)
    print(f"  panel_region_month_nursetype.csv: {len(p2)} rows")

    # By band-equivalent seniority
    sen = nurses[nurses['nurse_seniority'].isin(['Band 5', 'Band 6', 'Band 7+', 'Manager'])]
    p3 = aggregate(sen, ['region', 'year_month', 'nurse_seniority'], 'region_month_seniority')
    p3.to_csv(OUT_DIR / 'panel_region_month_seniority.csv', index=False)
    print(f"  panel_region_month_seniority.csv: {len(p3)} rows")

    # Volume series (proxy for private-sector labour demand) — England-only,
    # all nurses (not just high-quality salary subset)
    nurses_all = df[
        (df['is_nurse'] == True) & (df['region'].isin(ENGLISH_REGIONS))
    ].copy()
    nurses_all['year_month'] = nurses_all['scrape_date'].dt.to_period('M').astype(str)
    vol_all = (
        nurses_all.groupby(['region', 'year_month'])
        .size()
        .reset_index(name='n_nursing_postings_total')
    )
    vol_hq = nurses.groupby(['region', 'year_month']).size().reset_index(name='n_nursing_postings_hq')
    volume = vol_all.merge(vol_hq, on=['region', 'year_month'], how='outer').fillna(
        {'n_nursing_postings_total': 0, 'n_nursing_postings_hq': 0}
    )
    volume.to_csv(OUT_DIR / 'volume_region_month.csv', index=False)
    print(f"  volume_region_month.csv: {len(volume)} rows")

    # Diagnostics
    print("\nDiagnostics:")
    print(f"  Date range: {nurses['year_month'].min()} to {nurses['year_month'].max()}")
    print(f"  Months: {nurses['year_month'].nunique()}")
    print(f"  Regions covered: {nurses['region'].nunique()}")
    cells = nurses.groupby(['region', 'year_month']).size()
    n_cells_total = nurses['region'].nunique() * nurses['year_month'].nunique()
    print(f"  Cells populated: {len(cells)} of {n_cells_total} possible")
    print(f"  Cells with n<10:  {(cells < 10).sum()} ({(cells < 10).sum() / len(cells) * 100:.1f}%)")
    print(f"  Cells with n>=30: {(cells >= 30).sum()} ({(cells >= 30).sum() / len(cells) * 100:.1f}%)")
    print(f"  Median cell size: {int(cells.median())}")
    print(f"  Mean cell size:   {cells.mean():.1f}")

    # Per-region cell density
    print("\n  Months with n>=10 by region:")
    region_density = nurses.groupby('region').apply(
        lambda r: (r.groupby('year_month').size() >= 10).sum(),
        include_groups=False,
    ).sort_values(ascending=False)
    n_months = nurses['year_month'].nunique()
    for region, n_good_cells in region_density.items():
        print(f"    {region}: {n_good_cells} of {n_months} months")

    readme = OUT_DIR / 'README.md'
    readme.write_text(
        f"""# WBP panel build — {pd.Timestamp.now().strftime('%Y-%m-%d')}

Built from `adzuna_deduped_patched.csv` ({len(df):,} job postings).

Filter: NMC-registered nurses (RGN/RMN/RNLD/RSCN), high-quality salaries,
English region only (Scotland and Unknown dropped — can't merge to NHS
England trust geography).

After filter: {len(nurses):,} postings.

Cell-suppression: any cell with n<{MIN_N_PER_CELL} postings has salary stats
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

Sample size: {nurses['year_month'].nunique()} months x {nurses['region'].nunique()} regions
= {nurses['year_month'].nunique() * nurses['region'].nunique()} potential cells.
""",
        encoding='utf-8',
    )
    print(f"\nAll outputs written to: {OUT_DIR}")
    print("Safe to sync to the WBP repo.")


if __name__ == "__main__":
    main()