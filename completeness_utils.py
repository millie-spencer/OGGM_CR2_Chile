"""
completeness_utils.py

Shared streamflow-gauge daily-completeness criteria (Alexis Caro's thresholds),
used by 02_final_basin_set.ipynb and 03_glacier_streamflow_fraction.ipynb
(and any other notebook that imports assess_completeness).

Any future change to the completeness criteria should be made HERE ONLY,
so every notebook stays in sync automatically.

HYDROLOGICAL YEAR (changed 2026-12-01, agreed with Alexis Caro):
  April 1 to March 31, labeled by the year it STARTS in
  (water year 2005 = April 2005 to March 2006, "2005/06").
  Study period 2000-2019 -> water years 2000 to 2018
  (April 2000 to March 2019, 19 water years). Earlier versions of this file
  used a December-November year; the thresholds below are unchanged.

TWO-ZONE RULE (thresholds scaled to 19 water years, 2026-12-01):
  North/Central (lat > -38S): >= 5 complete water years in 2000-2009 (10 years)
                               AND >= 4 complete water years in 2010-2018 (9 years)
  South         (lat <= -38S): >= 9 complete water years in 2000-2018 (19 years)
  (Caro's original thresholds, 5 + 5 and 10, were set for 20 calendar years.)

A water year is "complete" if:
  Summer months (Dec-Apr): >= 70% of days non-NaN and Q >= 0,
    and all 5 of Apr, Dec, Jan, Feb, Mar must meet this threshold
    (April at the start of the water year; Dec-Mar at its end)
  Winter months (May-Nov): >= 50% of days non-NaN and Q >= 0,
    and at least 4 of the 7 winter months must meet this threshold
"""

import calendar
import numpy as np

LAT_BOUNDARY           = -38.0
WATER_YEAR_START_MONTH = 4                          # April
WATER_YEARS            = list(range(2000, 2019))    # 2000/01 ... 2018/19
SUMMER_MONTHS          = [12, 1, 2, 3, 4]
WINTER_MONTHS          = [5, 6, 7, 8, 9, 10, 11]
SUMMER_THRESHOLD       = 0.70
WINTER_THRESHOLD       = 0.50
MIN_PRE2010            = 5                          # of 10 water years, 2000-2009
MIN_POST2010           = 4                          # of 9 water years, 2010-2018
MIN_TOTAL_SOUTH        = 9                          # of 19 water years, 2000-2018


def water_year(m):
    """Water year label (start year) for a DataFrame with 'year' and 'month' columns."""
    return np.where(m['month'] >= WATER_YEAR_START_MONTH, m['year'], m['year'] - 1)


def water_year_months(wy):
    """(calendar year, month) pairs of water year wy, in order (Apr wy ... Mar wy+1)."""
    return [(wy if mo >= WATER_YEAR_START_MONTH else wy + 1, mo)
            for mo in list(range(WATER_YEAR_START_MONTH, 13)) + list(range(1, WATER_YEAR_START_MONTH))]


def days_in_month(year, month):
    return calendar.monthrange(year, month)[1]


def month_completeness(q_day, q_day_col, year, month):
    """
    Fraction of days with valid Q in a given year-month.

    q_day: the full daily Q DataFrame (must have 'year' and 'month' columns)
    q_day_col: Series of Q values for one gauge, aligned to q_day's index
    """
    mask = (q_day['year'] == year) & (q_day['month'] == month)
    vals = q_day_col[mask]
    if len(vals) == 0:
        return 0.0
    n_valid = (vals.notna() & (vals >= 0)).sum()
    return n_valid / days_in_month(year, month)


def assess_completeness(q_day, gauge_id, cen_lat):
    """
    Assess whether one gauge passes the daily-completeness criteria.

    q_day: the full daily Q DataFrame (must have 'year', 'month' columns
           and one column per gauge_id; must cover April 2000 to March 2019)
    gauge_id: the gauge to assess (must match a column name in q_day)
    cen_lat: the gauge's centroid latitude (determines N/C vs S zone)

    Returns a dict: passes, reason, n_complete, n_pre2010, n_post2010,
    complete_years (water-year labels, start year)
    """
    if gauge_id not in q_day.columns:
        return {'passes': False, 'reason': 'no Q column',
                'n_complete': 0, 'n_pre2010': 0, 'n_post2010': 0,
                'complete_years': []}

    col = q_day[gauge_id]

    complete_years = []
    for wy in WATER_YEARS:
        frac = {mo: month_completeness(q_day, col, y, mo) for y, mo in water_year_months(wy)}
        summer_ok = all(frac[mo] >= SUMMER_THRESHOLD for mo in SUMMER_MONTHS)
        winter_ok = sum(frac[mo] >= WINTER_THRESHOLD for mo in WINTER_MONTHS) >= 4
        if summer_ok and winter_ok:
            complete_years.append(wy)

    n_pre  = sum(1 for y in complete_years if y <= 2009)
    n_post = sum(1 for y in complete_years if y >= 2010)
    n_tot  = len(complete_years)

    if cen_lat > LAT_BOUNDARY:
        passes = (n_pre >= MIN_PRE2010 and n_post >= MIN_POST2010)
        reason = (f'OK (N/C): {n_pre} in 2000-09, {n_post} in 2010-18'
                  if passes else
                  f'FAIL (N/C): {n_pre} in 2000-09, {n_post} in 2010-18')
    else:
        passes = (n_tot >= MIN_TOTAL_SOUTH)
        reason = (f'OK (S): {n_tot} complete water years'
                  if passes else
                  f'FAIL (S): only {n_tot} complete water years')

    return {
        'passes':         passes,
        'reason':         reason,
        'n_complete':     n_tot,
        'n_pre2010':      n_pre,
        'n_post2010':     n_post,
        'complete_years': complete_years,
    }
