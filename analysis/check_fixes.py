# Checks that each agreed fix is present (and stale code absent) in the notebooks' code cells
import json

def code(nb):
    cells = json.load(open(f'{nb}.ipynb'))['cells']
    return '\n'.join(''.join(c['source']) for c in cells if c['cell_type'] == 'code')

N = {'02': '02_final_basin_set', '03': '03_glacier_streamflow_fraction', '04': '04_regression_analysis',
     '05': '05_megadrought_analysis', '06': '06_key_findings_summary'}
CHECKS = [  # (notebook, what, substring, should_be_present)
    ('02', 'upstream swap list',                    'PREFER_UPSTREAM = {', True),
    ('02', 'swap used in exclusion loop',           'build_units(AUTO_EXCLUDE | PREFER_UPSTREAM)', True),
    ('02', 'swap used in final set',                'set(AUTO_EXCLUDE) | PREFER_UPSTREAM', True),
    ('03', 'Cell 17: empty-table fix',              'FC_COLS', True),
    ('03', 'Cell 17d: dict fix',                    'next(iter(DATASETS))', True),
    ('03', 'Cell 17d: 20x masking',                 'MASK_RATIO = 20', True),
    ('03', 'Cell 17e: saves masked results',        "RESULTS_final.pkl', 'wb'", True),
    ('03', 'Fig 1 title',                           'excluding marine-terminating', True),
    ('04', 'loads masked results',                  'RESULTS_final.pkl', True),
    ('04', 'basin-set folder',                      "BASIN_SET = 'final_basin_set'", True),
    ('05', 'loads masked results',                  'RESULTS_final.pkl', True),
    ('05', 'reads regression from right folder',    'regression/final_basin_set', True),
    ('05', 'decomposition: all zone files summed',  'acc[gauge_id]', True),
    ('05', 'decomposition: 10% share rule',         'SHARE_MIN_REL', True),
    ('05', 'stale WA1/Aconcagua text removed',      'Aconcagua/Maipo/Bio-Bio', False),
    ('05', '"ice melt" wording removed',            'ice melt volume increasing', False),
    ('06', 'loads masked results',                  'RESULTS_final.pkl', True),
    ('06', 'marine glaciers filtered',              "['TermType'] != 1", True),
    ('06', 'zones grouped by main zone',            "info['clusters'][0] == cluster", True),
    ('06', 'spread cell: years selected by year',   "'hydro_year' in ds.coords", True),
    ('06', 'MB timeseries: NaN-safe average',       'nan_wavg', True),
    ('06', 'decomposition: all zone files summed',  'acc[gauge_id]', True),
    ('06', 'decomposition: 10% share rule',         'SHARE_MIN_REL', True),
    ('06', 'lag: switch, lag 0 for main results',   "LAG_MODE    = 'none'", True),
    ('06', 'lag: positive correlations only',       'best_r, best_lag = -np.inf, 0', True),
    ('06', 'lag helper: shift before year filter',  'filter AFTER shifting', True),
    ('06', 'climate plot: WA5 safe',                'CL_PLOT', True),
    ('06', 'maps: final basins drawn on top',       'is_final = bounds', True),
    ('06', 'map 2c: final basins drawn on top',     'is_final_2c', True),
    ('06', 'maps: old "melt fraction" label gone',  "label='Glacier melt fraction'", False),
    ('06', '3a/3b: missing-month fix',              "m = m.dropna(subset=['glac_shifted', 'q_m3_mon'])", True),
    ('06', '3a/3b: old one-sided line gone',        "m = m[m['q_m3_mon'].notna()]", False),
    ('06', '3c: uses fixed lag helper',             'get_lag_corrected_monthly(gauge_id, ds_name, cl)', True),
    ('06', '3d: SE includes intercept',             'X1 = np.column_stack', True),
    ('06', 'peak water: zone-wide runoff',          'def zone_runoff', True),
    ('06', 'peak water: centered quad fit',         'X0 = 2010.0', True),
]
src = {k: code(v) for k, v in N.items()}
bad = 0
for nb, what, s, want in CHECKS:
    n = src[nb].count(s)
    ok = (n > 0) == want
    bad += not ok
    print(f'{"OK " if ok else "XX "} {nb}  {what:42s} {"found" if n else "not found"}{f" ({n}x)" if n > 1 else ""}')
print(f'\n{len(CHECKS) - bad}/{len(CHECKS)} checks pass')