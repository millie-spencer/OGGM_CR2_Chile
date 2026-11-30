# Height gap between each product's grid cell and the glaciers, and how much of the
# temperature difference between products comes from lapse-rate extrapolation over that gap.
import glob, os
import numpy as np, pandas as pd, netCDF4

ROOT  = '/Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output'
ZONES = ['OT3','DA1','DA2','DA3','WA1','WA2','WA3','WA4','WA5','WA6']
DS    = ['CR2MET', 'ERA5', 'CRU']
LR    = {z: -0.0065 for z in ZONES}; LR['DA1'] = -0.008        # same lapse rates as the runs (LR_Pf.csv)

rows = []
for ds in DS:
    for z in ZONES:
        st = glob.glob(f'{ROOT}/{ds}/{z}/**/glacier_statistics*.csv', recursive=True)
        if not st:
            print('no glacier_statistics for', ds, z); continue
        s = pd.read_csv(st[0]).set_index('rgi_id')
        ecol = 'flowline_mean_elev' if 'flowline_mean_elev' in s.columns else 'dem_mean_elev'
        files = glob.glob(f'{ROOT}/{ds}/{z}/**/climate_historical.nc', recursive=True)
        print(f'{ds} {z}: {len(files)} glaciers (elevation column: {ecol})', flush=True)
        for f in files:
            rgi = os.path.basename(os.path.dirname(f))
            if rgi not in s.index:
                continue
            with netCDF4.Dataset(f) as d:
                attrs = d.ncattrs()
                href  = float(d.getncattr('uncorrected_ref_hgt' if 'uncorrected_ref_hgt' in attrs else 'ref_hgt'))
                tv    = d.variables['time']
                yrs   = np.array([x.year for x in netCDF4.num2date(tv[:], tv.units, getattr(tv, 'calendar', 'standard'))])
                temp  = np.asarray(d.variables['temp'][:], dtype=float)
            sel = (yrs >= 2000) & (yrs <= 2019)
            rows.append(dict(ds=ds, zone=z, rgi_id=rgi, area=s.loc[rgi, 'rgi_area_km2'],
                             elev=s.loc[rgi, ecol], ref_hgt=href, t_cell=temp[sel].mean()))

df = pd.DataFrame(rows).dropna(subset=['area', 'elev', 'ref_hgt', 't_cell'])
df['gap_m']     = df['elev'] - df['ref_hgt']                         # + = glacier above the grid cell
df['t_glacier'] = df['t_cell'] + df['zone'].map(LR) * df['gap_m']    # raw T at glacier elevation (no calibration bias)
df.to_csv(f'{ROOT}/height_gap_per_glacier.csv', index=False)

wavg = lambda g, c: np.average(g[c], weights=g['area'])
tab = (df.groupby(['zone', 'ds'])
         .apply(lambda g: pd.Series({'gap_m': wavg(g, 'gap_m'), 't_cell': wavg(g, 't_cell'), 't_glacier': wavg(g, 't_glacier')}))
         .unstack('ds').reindex(ZONES))
pd.set_option('display.width', 200)
print('\nArea-weighted means 2000-2019 (gap = glacier elevation minus grid-cell elevation):')
print(tab.round(1).to_string())

print('\nTemperature difference at glacier elevation vs CR2MET, split into its two parts (°C):')
print(f'{"Zone":5s} {"Product":7s} {"total":>7s} {"from extrapolation (LR x gap diff)":>36s} {"from grid-cell temperature":>28s}')
for z in ZONES:
    if z not in tab.index or tab.loc[z].isna().all():
        continue
    for ds in ['ERA5', 'CRU']:
        tot   = tab.loc[z, ('t_glacier', ds)] - tab.loc[z, ('t_glacier', 'CR2MET')]
        extra = LR[z] * (tab.loc[z, ('gap_m', ds)] - tab.loc[z, ('gap_m', 'CR2MET')])
        cell  = tab.loc[z, ('t_cell', ds)] - tab.loc[z, ('t_cell', 'CR2MET')]
        print(f'{z:5s} {ds:7s} {tot:+7.1f} {extra:+36.1f} {cell:+28.1f}')

tab.to_csv(f'{ROOT}/height_gap_by_zone.csv')
print(f'\nSaved {ROOT}/height_gap_by_zone.csv and height_gap_per_glacier.csv')