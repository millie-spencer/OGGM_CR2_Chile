#!/usr/bin/env python
"""Interannual inputs, parameters and outputs by zone and climate product, 2000-2019 (figure for Ale).

Rows of the figure (columns = zones OT3 ... WA6, three products per panel):
  inputs   : temperature at mean glacier elevation (solid = as used by the model, i.e. with the
             calibrated temperature bias; dashed = raw), precipitation x Pf, solid share of precipitation
  outputs  : specific mass balance (mb.csv), melt on glacier and glacier runoff (melt + rain on glacier)
             from run_output, all in m w.e. per year over the modeled glacier area
  params   : mu* and temperature bias per glacier (fixed in time in OGGM 1.5.3, so shown as boxplots)

Same lapse rates, Pf, snow/rain thresholds (0/2 C) and glacier selection as summarize_inputs_2000_2019.py.
Climate is aggregated by calendar year. Areas weight the zone means (RGI area for climate and SMB,
modeled area for melt and runoff).

Run from analysis/:   python interannual_inputs_outputs.py
The first run reads every climate_historical.nc (slow, like summarize_inputs); it caches one CSV per
product and zone in Output/interannual_inputs_outputs/, so later runs only redraw the figure.
"""
import glob, os
import numpy as np, pandas as pd, xarray as xr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT  = '/Users/milliespencer/v2_CR2_OGGM_project_11_2026'
OUT   = f'{ROOT}/Output/interannual_inputs_outputs'
os.makedirs(OUT, exist_ok=True)
par   = pd.read_csv(f'{ROOT}/files_chile_OGGM_climate_comparison/LR_Pf.csv').set_index('Cluster')
Z     = ['OT3', 'DA1', 'DA2', 'DA3', 'WA1', 'WA2', 'WA3', 'WA4', 'WA5', 'WA6']
DS    = ['CR2MET', 'ERA5', 'CRU']
TAG   = {'CR2MET': 'TC', 'ERA5': 'ERA5', 'CRU': 'CRU'}
COL   = {'CR2MET': '#e74c3c', 'ERA5': '#3498db', 'CRU': '#2ecc71'}
YEARS = list(range(2000, 2020))
YEAR_OFFSET = 1          # run_output index 0 = 1999 spin-up, index 1 = 2000 (as in notebook 03)


def glacier_stats(ds, z):
    s = f'{ROOT}/Output/{ds}/{z}/RGI_{z}/b_080/L3/summary/'
    g = pd.read_csv(s + f'glacier_statistics__{z}.csv')
    g = g[g['mu_star_glacierwide'].notna()]
    if 'flowline_mean_elev' not in g.columns:
        c = pd.read_csv(s + f'climate_statistics__{z}.csv')[['rgi_id', 'flowline_mean_elev']]
        g = g.merge(c, on='rgi_id')
    return g


def climate_per_glacier(ds, z):
    """Annual climate at mean glacier elevation for every calibrated glacier (cached)."""
    cache = f'{OUT}/climate_{ds}_{z}.csv'
    if os.path.exists(cache):
        return pd.read_csv(cache)
    g = glacier_stats(ds, z)
    lr, pf = par.loc[z, 'LR'], par.loc[z, 'Pf']
    recs = []
    for _, r in g.iterrows():
        f = glob.glob(f'{ROOT}/Output/{ds}/{z}/per_glacier/*/*/{r.rgi_id}/climate_historical.nc')
        if not f:
            continue
        with xr.open_dataset(f[0]) as nc:
            nc = nc.sel(time=slice('2000-01-01', '2019-12-31'))
            ref     = float(nc.attrs['ref_hgt'])
            ref_raw = float(nc.attrs.get('uncorrected_ref_hgt', ref))
            h       = r['flowline_mean_elev']
            t_cal   = nc['temp'].values + lr * (h - ref)
            t_raw   = nc['temp'].values + lr * (h - ref_raw)
            p       = pf * nc['prcp'].values
            yr      = nc['time'].dt.year.values
        frac_sol = np.clip((2.0 - t_cal) / 2.0, 0, 1)
        a = (pd.DataFrame({'year': yr, 'T': t_cal, 'T_raw': t_raw, 'P': p, 'snow': frac_sol * p})
               .groupby('year').agg(T=('T', 'mean'), T_raw=('T_raw', 'mean'), P=('P', 'sum'), snow=('snow', 'sum')))
        a = a.reset_index()
        a['rgi_id'], a['area'] = r.rgi_id, r['rgi_area_km2']
        a['mu'], a['T_bias'] = r['mu_star_glacierwide'], lr * (ref_raw - ref)
        recs.append(a)
    d = pd.concat(recs, ignore_index=True) if recs else pd.DataFrame()
    d.to_csv(cache, index=False)
    print(f'  {ds} {z}: climate for {d["rgi_id"].nunique() if len(d) else 0} glaciers (cached)', flush=True)
    return d


def zone_climate(d):
    w = d['area']
    out = d.assign(wT=d['T'] * w, wTr=d['T_raw'] * w, wP=d['P'] * w, wS=d['snow'] * w).groupby('year').agg(
        wT=('wT', 'sum'), wTr=('wTr', 'sum'), wP=('wP', 'sum'), wS=('wS', 'sum'), w=('area', 'sum'))
    return pd.DataFrame({'T': out['wT'] / out['w'], 'T_raw': out['wTr'] / out['w'], 'P': out['wP'] / out['w'],
                         'snow_pct': 100 * out['wS'] / out['wP']}).reindex(YEARS)


def zone_outputs(ds, z):
    """Annual SMB (mb.csv), melt and runoff (run_output) for the zone, m w.e./yr."""
    res = pd.DataFrame(index=YEARS, columns=['smb', 'melt', 'runoff'], dtype=float)
    g = glacier_stats(ds, z).set_index('rgi_id')
    f = f'{ROOT}/Output/{ds}/{z}/mb.csv'
    if os.path.exists(f):
        mb = pd.read_csv(f).set_index('rgi_id')
        mb = mb[mb.columns[:20]] / 1000                          # mm w.e. -> m w.e.; columns 0..19 = 2000..2019
        mb.columns = YEARS
        w = g['rgi_area_km2'].reindex(mb.index)
        ok = w.notna()
        mb, w = mb[ok], w[ok]
        res['smb'] = (mb.mul(w, axis=0).sum() / mb.notna().mul(w, axis=0).sum()).values
    f = f'{ROOT}/Output/{ds}/{z}/run_output_2000_2019_hydro_{TAG[ds]}_{z}.nc'
    if os.path.exists(f):
        with xr.open_dataset(f) as nc:
            cal = np.asarray(nc['calendar_month_2d'].values).ravel()[:12]
            if cal[0] != 1:
                print(f'  WARNING {ds} {z}: calendar_month_2d starts at {cal[0]}, not January')
            sl   = slice(YEAR_OFFSET, YEAR_OFFSET + len(YEARS))
            melt = np.nansum(nc['melt_on_glacier_monthly'].values[sl], axis=(1, 2)) / 1000     # kg -> m3 w.e.
            liq  = np.nansum(nc['liq_prcp_on_glacier_monthly'].values[sl], axis=(1, 2)) / 1000
            area = np.nansum(nc['area'].values[sl], axis=1)                                     # m2
        res['melt']   = melt / area
        res['runoff'] = (melt + liq) / area
    return res


def build_tables():
    zone_year, per_glacier = [], []
    for ds in DS:
        for z in Z:
            d = climate_per_glacier(ds, z)
            if len(d) == 0:
                continue
            zc = zone_climate(d).join(zone_outputs(ds, z))
            zc.index.name = 'year'
            zone_year.append(zc.reset_index().assign(dataset=ds, zone=z))
            per_glacier.append(d.drop_duplicates('rgi_id')[['rgi_id', 'area', 'mu', 'T_bias']].assign(dataset=ds, zone=z))
    zy = pd.concat(zone_year, ignore_index=True)
    pg = pd.concat(per_glacier, ignore_index=True)
    zy.to_csv(f'{OUT}/zone_year_inputs_outputs.csv', index=False)
    pg.to_csv(f'{OUT}/glacier_parameters.csv', index=False)
    return zy, pg


ROWS = [('T',        'Temperature at mean\nglacier elevation (°C)', 'line'),
        ('P',        'Precipitation × Pf\n(mm/yr)',                 'line'),
        ('snow_pct', 'Solid share of\nprecipitation (%)',           'line'),
        ('smb',      'Mass balance\n(m w.e./yr)',                   'line'),
        ('melt',     'Melt on glacier\n(m w.e./yr)',                'line'),
        ('runoff',   'Glacier runoff, melt + rain\n(m w.e./yr)',    'line'),
        ('mu',       'μ* per glacier\n(mm w.e. K⁻¹ month⁻¹)',       'box'),
        ('T_bias',   'Glacier area needing a\ntemperature bias (%)',  'biasbar')]   # bar = % of area; label = mean bias of those glaciers


def plot(zy, pg):
    fig, axes = plt.subplots(len(ROWS), len(Z), figsize=(2.9 * len(Z), 2.2 * len(ROWS)))
    for j, z in enumerate(Z):
        for i, (var, lab, kind) in enumerate(ROWS):
            ax = axes[i, j]
            if kind == 'line':
                for ds in DS:
                    s = zy[(zy['zone'] == z) & (zy['dataset'] == ds)].set_index('year')[var]
                    ax.plot(s.index, s.values, color=COL[ds], lw=1.3, label=ds)
                    if var == 'T':
                        r = zy[(zy['zone'] == z) & (zy['dataset'] == ds)].set_index('year')['T_raw']
                        ax.plot(r.index, r.values, color=COL[ds], lw=0.8, ls='--', alpha=0.7)
                if var == 'smb':
                    ax.axhline(0, color='grey', lw=0.6)
                ax.set_xlim(1999.5, 2019.5)
                ax.set_xticks([2000, 2010, 2019])
                ax.tick_params(labelsize=7, labelbottom=(i == 5))
            elif kind == 'biasbar':
                for k, ds in enumerate(DS):
                    g = pg[(pg['zone'] == z) & (pg['dataset'] == ds)]
                    b = g['T_bias'].abs() > 0.01
                    pct = 100 * g.loc[b, 'area'].sum() / g['area'].sum() if len(g) else np.nan
                    ax.bar(k + 1, pct, color=COL[ds], alpha=0.75, width=0.6)
                    if b.any():
                        mb = np.average(g.loc[b, 'T_bias'], weights=g.loc[b, 'area'])
                        ax.text(k + 1, pct + 3, f'{mb:+.1f}°', ha='center', va='bottom', fontsize=7)
                ax.set_ylim(0, 115)
                ax.set_xticks([1, 2, 3]); ax.set_xticklabels(['CR2', 'ERA5', 'CRU'], fontsize=7)
                ax.tick_params(axis='y', labelsize=7)
            else:
                data = [pg[(pg['zone'] == z) & (pg['dataset'] == ds)][var].dropna().values for ds in DS]
                bp = ax.boxplot(data, patch_artist=True, showfliers=False, widths=0.6)
                for patch, ds in zip(bp['boxes'], DS):
                    patch.set_facecolor(COL[ds]); patch.set_alpha(0.6)
                for med in bp['medians']:
                    med.set_color('k')
                ax.set_xticks([1, 2, 3]); ax.set_xticklabels(['CR2', 'ERA5', 'CRU'], fontsize=7)
                ax.tick_params(axis='y', labelsize=7)
            ax.grid(True, alpha=0.25)
            if i == 0:
                ax.set_title(z, fontsize=11, fontweight='bold')
            if j == 0:
                ax.set_ylabel(lab, fontsize=8)
    handles = [plt.Line2D([0], [0], color=COL[ds], lw=2, label=ds) for ds in DS] + \
              [plt.Line2D([0], [0], color='grey', lw=0.8, ls='--', label='raw temperature (before calibration bias)')]
    fig.legend(handles=handles, loc='lower center', ncol=4, fontsize=9, bbox_to_anchor=(0.5, -0.005))
    fig.suptitle('Inputs, calibrated parameters and outputs by zone and climate product, 2000-2019 '
                 '(area-weighted; μ* and temperature bias are fixed in time;\n'
                 'bottom row: share of glacier area that needed a temperature bias, labeled with the '
                 'area-weighted mean bias of those glaciers)', fontsize=12)
    plt.tight_layout(rect=[0, 0.02, 1, 0.98])
    for ext in ('png', 'pdf'):
        plt.savefig(f'{OUT}/interannual_inputs_params_outputs.{ext}', dpi=200, bbox_inches='tight')
    print(f'Saved {OUT}/interannual_inputs_params_outputs.png and .pdf')


if __name__ == '__main__':
    zy, pg = build_tables()
    print('\n2000-2019 means by zone (check against summarize_inputs output):')
    print(zy.groupby(['zone', 'dataset'])[['T', 'P', 'snow_pct', 'smb', 'melt', 'runoff']].mean()
            .reindex(Z, level=0).round(2).to_string())
    plot(zy, pg)