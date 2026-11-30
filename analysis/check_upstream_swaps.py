# Old downstream gauge vs new upstream gauge: streamflow change 2000-09 -> 2010-19, and the new gauges' glacier fractions
import pickle, numpy as np, pandas as pd

BASE = '/Users/milliespencer/v2_CR2_OGGM_project_11_2026'
CAM  = f'{BASE}/Full_CAMELS_all_basins/CAMELS_CL_v202201'
RES  = f'{BASE}/Output/results_final_basins'

q = pd.read_csv(f'{CAM}/q_m3s_mon.csv')
q = q[(q['year'] >= 2000) & (q['year'] <= 2019)]
q.columns = [str(c) for c in q.columns]

PAIRS = [('5423003', '5410002', 'Aconcagua: Romeral -> Chacabuquito'),
         ('5748001', '5710001', 'Maipo: Cabimbao -> El Manzano'),
         ('5748001', '5722002', 'Maipo: Cabimbao -> Mapocho Los Almendros'),
         ('4558001', '4503001', 'Limari: Panamericana -> Hurtado Angostura de Pangue'),
         ('2104002', '2101001', 'Loa: Conchi -> Lequena')]

def qchg(g):
    if g not in q.columns:
        return np.nan, np.nan, np.nan
    a = q.loc[q['year'] < 2010, g].mean(); b = q.loc[q['year'] >= 2010, g].mean()
    return a, b, 100 * (b - a) / a

print('Streamflow (m3/s, mean of monthly values) and change 2000-09 -> 2010-19')
print(f'{"Swap":48s} {"old 00-09":>9s} {"old 10-19":>9s} {"old chg":>8s} | {"new 00-09":>9s} {"new 10-19":>9s} {"new chg":>8s}')
for old, new, label in PAIRS:
    oa, ob, oc = qchg(old); na, nb, nc = qchg(new)
    print(f'{label:48s} {oa:9.2f} {ob:9.2f} {oc:+7.0f}% | {na:9.2f} {nb:9.2f} {nc:+7.0f}%')

R = pickle.load(open(f'{RES}/RESULTS_final.pkl', 'rb'))
print('\nNew gauges in the final set: mean annual glacier fraction (complete years, months with Q)')
print(f'{"gauge":9s} {"name":38s} {"CR2MET":>7s} {"ERA5":>7s} {"CRU":>7s}  glaciers  glacier km2')
for _, new, _ in PAIRS:
    row = []
    for ds in ['CR2MET', 'ERA5', 'CRU']:
        r = R[ds].get(new)
        if r is None:
            row.append(np.nan); continue
        m = r['monthly'].dropna(subset=['glacier_runoff_m3', 'q_m3_mon'])
        m = m[m['year'].isin(r.get('complete_years', range(2000, 2020)))]
        ann = m.groupby('year')[['glacier_runoff_m3', 'q_m3_mon']].sum()
        ann = ann[ann['q_m3_mon'] > 0]
        row.append(100 * (ann['glacier_runoff_m3'] / ann['q_m3_mon']).mean())
    r0 = R['CR2MET'].get(new, {})
    print(f'{new:9s} {str(r0.get("gauge_name", ""))[:38]:38s} {row[0]:6.1f}% {row[1]:6.1f}% {row[2]:6.1f}%  '
          f'{r0.get("n_glaciers", np.nan):>8}  {r0.get("glacier_area_km2", np.nan):10.1f}')

try:
    p = pd.read_csv(f'{RES}/pct_months_runoff_over_streamflow_final.csv', dtype={0: str}, index_col=0)
    p.index = p.index.astype(str)
    print('\n% of months with glacier runoff > streamflow (notebook 03 Cell 17c), new gauges:')
    print(p.loc[[n for _, n, _ in PAIRS if n in p.index]].round(1).to_string())
except Exception as e:
    print('\n(no Cell 17c file yet:', e, ')')