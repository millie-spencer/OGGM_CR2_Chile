#!/usr/bin/env python
"""Check that the April-March water year is used everywhere and nothing from the old
December-November year is left. Run from analysis/ AFTER run_02_06.sh has finished:

    python verify_water_year.py

Three layers:
  1. completeness_utils.py      : the April-March definition is the one Python imports
  2. notebook code (02-06)      : no December-November water-year code left
  3. results on disk            : RESULTS_final.pkl was built with the new criteria
                                  (stored complete years recomputed and compared), the
                                  notebooks were rerun, and which output files are older
                                  than this run (not regenerated)
"""
import os, re, sys, glob, json, pickle, datetime
import pandas as pd

REPO     = '/Users/milliespencer/OGGM_CR2_Chile'
ANALYSIS = f'{REPO}/analysis'
OUT      = '/Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output'
Q_DAY    = ('/Users/milliespencer/v2_CR2_OGGM_project_11_2026/Full_CAMELS_all_basins/'
            'CAMELS_CL_v202201/q_m3s_day.csv')
NBS      = ['02_final_basin_set', '03_glacier_streamflow_fraction', '04_regression_analysis',
            '05_megadrought_analysis', '06_key_findings_summary']
problems = []

def check(ok, msg):
    print(('  OK    ' if ok else '  FAIL  ') + msg)
    if not ok:
        problems.append(msg)

# ── 1. completeness_utils ────────────────────────────────────────────────────
print('1. completeness_utils.py')
sys.path.insert(0, REPO)
import completeness_utils as cu
check(getattr(cu, 'WATER_YEAR_START_MONTH', None) == 4, 'WATER_YEAR_START_MONTH = 4 (April)')
check(getattr(cu, 'WATER_YEARS', None) == list(range(2000, 2019)), 'WATER_YEARS = 2000 ... 2018')
check(os.path.abspath(cu.__file__).startswith(REPO), f'imported from {cu.__file__}')
src = open(cu.__file__).read()
check('year - 1, 12' not in src, 'no December-of-previous-year rule left in the file')

# ── 2. notebook code ─────────────────────────────────────────────────────────
print('\n2. Notebook code')
OLD_PATTERNS = [r"==\s*12,\s*m\[['\"]year['\"]\]\s*\+\s*1",      # old water_year expression
                r"Dec-Nov", r"year\s*-\s*1,\s*12"]
NEW_IMPORT   = 'from completeness_utils import water_year'
NEW_INLINE   = "m['month'] >= 4, m['year'], m['year'] - 1"
for nb in NBS:
    cells = json.load(open(f'{ANALYSIS}/{nb}.ipynb'))['cells']
    code  = '\n'.join(''.join(c['source']) for c in cells if c['cell_type'] == 'code')
    hits  = [p for p in OLD_PATTERNS if re.search(p, code)]
    check(not hits, f'{nb}: no December-November code' + (f' (found {hits})' if hits else ''))
    if nb in ('03_glacier_streamflow_fraction', '05_megadrought_analysis'):
        check(NEW_IMPORT in code, f'{nb}: imports water_year from completeness_utils')
    if nb == '04_regression_analysis':
        check(code.count(NEW_INLINE) == 4, f'{nb}: April rule in 4 cells (found {code.count(NEW_INLINE)})')
    if nb == '06_key_findings_summary':
        check(code.count(NEW_INLINE) == 3, f'{nb}: April rule in 3 places (found {code.count(NEW_INLINE)})')
    errs = [o for c in cells if c['cell_type'] == 'code' for o in c.get('outputs', [])
            if o.get('output_type') == 'error']
    check(not errs, f'{nb}: no error outputs saved in the notebook')

# ── 3. results on disk ───────────────────────────────────────────────────────
print('\n3. Results on disk')
logs = sorted(glob.glob(f'{ANALYSIS}/run_log_*.txt'), key=os.path.getmtime)
log  = logs[-1]
start = datetime.datetime.strptime(re.search(r'run_log_(\d{4}-\d{2}-\d{2}_\d{4})', log).group(1), '%Y-%m-%d_%H%M')
txt  = open(log).read()
print(f'  latest run log: {os.path.basename(log)} (started {start:%Y-%m-%d %H:%M})')
check('FAILED' not in txt and '=== finished' in txt, 'run log finished with no FAILED notebook')
check(all(f'=== {nb} ' in txt for nb in NBS), 'run log includes all of 02-06')
for nb in NBS:
    t = datetime.datetime.fromtimestamp(os.path.getmtime(f'{ANALYSIS}/{nb}.ipynb'))
    check(t >= start, f'{nb}.ipynb saved after the run started ({t:%H:%M})')

pkl = f'{OUT}/results_final_basins/RESULTS_final.pkl'
t = datetime.datetime.fromtimestamp(os.path.getmtime(pkl))
check(t >= start, f'RESULTS_final.pkl written after the run started ({t:%H:%M})')
R = pickle.load(open(pkl, 'rb'))
years = {y for ds in R for res in R[ds].values() if res for y in res['complete_years']}
check(max(years) <= 2018 and min(years) >= 2000,
      f'stored complete years are water years 2000-2018 (found {min(years)}-{max(years)})')

print('  recomputing completeness for every final basin with the current criteria ...')
q = pd.read_csv(Q_DAY, parse_dates=['date'])
q = q[(q['year'] >= 1999) & (q['year'] <= 2019)]
mismatch = []
for gid, res in R['CR2MET'].items():
    if res is None:
        continue
    c = cu.assess_completeness(q, gid, res['cen_lat'])
    if sorted(c['complete_years']) != sorted(res['complete_years']) or not c['passes']:
        mismatch.append(gid)
check(not mismatch, f'stored complete years match the April-March criteria for all '
                    f'{len(R["CR2MET"])} basins' + (f' (mismatch: {mismatch})' if mismatch else ''))

print('\n  Output files older than this run (not regenerated; review before using):')
n_old = 0
for d in ['final_basin_set', 'results_final_basins', 'regression/final_basin_set',
          'megadrought_analysis/final_basin_set', 'results_final_basins/megadrought_analysis']:
    for f in glob.glob(f'{OUT}/{d}/**/*.*', recursive=True):
        if datetime.datetime.fromtimestamp(os.path.getmtime(f)) < start:
            n_old += 1
            if n_old <= 40:
                print(f'    {f.replace(OUT + "/", "")}')
print(f'    {n_old} file(s) in total' + ('' if n_old <= 40 else ' (first 40 shown)'))

print('\n' + ('ALL CHECKS PASSED' if not problems else f'{len(problems)} CHECK(S) FAILED:'))
for p in problems:
    print('  - ' + p)
