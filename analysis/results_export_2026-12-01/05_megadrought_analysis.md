# 05 -- Megadrought Analysis: Climate Drivers, Recession, Aridity, and Long-Term Trends

Merged from `05_megadrought_analysis` and `06_megadrought_extensions`. Runs on one basin set: the final basins from `02_final_basin_set.ipynb`, with results from `03_glacier_streamflow_fraction.ipynb` (run both first; run `04_regression_analysis.ipynb` for the regression panels).

The drought amplification and decomposition (old 05 Sections IV and V), the lag analysis, lag-corrected fractions and peak water (old 06) are now in `06_key_findings_summary.ipynb`.

Sections
- **Climate drivers (basin-average CAMELS-CL, OGGM snowfall):** I. Load climate, II. Empirical validation of drought period definitions, III. Snow drought diagnosis, IV. Climate driver analysis
- **Becca:** recession coefficients, routing, spatial map, basin aridity, long-term aridity trend
- **Noah:** OGGM melt trend, mass-balance "bank account" test, melt/precip trend table, Ayala replication check, MB decomposition
- **Sanity checks:** mu_star comparison (Ale), seasonal definitions
- **Summary** of findings (old text, to be rewritten)

**Written findings (Summary section) come from the old 143-basin run. Rewrite them from the new output before citing.**

## Cell 0: Imports, paths, and data loading

    RESULTS loaded: 41 gauges
    Dropped by the high-fraction check: 0
    Final basins (n=41)
    Outputs will be saved to: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/megadrought_analysis/final_basin_set
    Cell 0 complete


## I. Load CAMELS-CL basin-average climate data

Basin-average monthly precipitation, temperature, and PET from
CAMELS-CL (CR2MET). Used to empirically validate drought period
definitions and diagnose drought drivers -- covering all 516 national CAMELS gauges.

    Loading CAMELS-CL climate...
    Precip: (240, 518)  Tmean: (240, 519)  PET: (240, 518)


    Bounds loaded: 516 CAMELS basins


## II. Empirical validation of drought period definitions

Confirms the three drought period definitions correspond to real
precipitation deficits, using basin-average CR2MET annual/seasonal
anomalies vs. the 2000-2009 baseline. Computed once using the
`all_glacierized` gauge set (broadest per-cluster station sample) --
see design note at the top of this notebook.

    Computing annual climate aggregations...
      WA3: no gauges found -- skipping
      WA5: no gauges found -- skipping
    Climate DataFrame built: (160, 6)
    
    Annual precipitation anomaly vs 2000-2009 baseline (%) by period:
    Cluster  Drought 1 (2010-2019)   Drought 2 (2013-2019)   Drought 3 (2015-2019) 
    --------------------------------------------------------------------------------
    OT3     -1.1%                    -5.3%                    -1.5%                  
    DA1     -9.5%                    -9.1%                    +1.9%                  
    DA2     -39.5%                    -36.8%                    -35.7%                  
    DA3     -31.7%                    -30.4%                    -28.6%                  
    WA1     -15.4%                    -14.8%                    -16.0%                  
    WA2     -5.4%                    -6.0%                    -8.0%                  
    WA4     +7.3%                    +6.2%                    +4.3%                  
    WA6     +6.8%                    +5.8%                    +3.1%                  



    
![png](05_megadrought_analysis_files/05_megadrought_analysis_7_1.png)
    


## III. Snow drought diagnosis (OGGM-based)

Uses OGGM's `snowfall_on_glacier_monthly` (actual simulated solid
precipitation at glacier elevation) rather than a basin-average
precip x fixed snow-fraction proxy. Framework follows Harpold et al.
(2017). Computed once (cluster/glacier level, not basin-set dependent).

    Loading OGGM snowfall on glacier for all clusters...


    Snowfall records: 600
    
    Snow drought classification -- Harpold et al. (2017) framework
    Cluster Dataset  Period                    Snow anom%  P anom%  T anom C  Classification
    ------------------------------------------------------------------------------------------
    OT3    CR2MET   Drought 1 (2010-2019)            -8.3%    -14.4%     +0.22C No snow drought
    OT3    CR2MET   Drought 2 (2013-2019)           -11.2%     +8.0%     +0.22C Dry snow drought
    OT3    CR2MET   Drought 3 (2015-2019)           -11.1%     -1.9%     +0.32C Warm snow drought
    
    DA1    CR2MET   Drought 1 (2010-2019)            -3.2%    -27.0%     +0.15C No snow drought
    DA1    CR2MET   Drought 2 (2013-2019)            +3.3%    -23.1%     +0.24C No snow drought
    DA1    CR2MET   Drought 3 (2015-2019)           +12.0%     -9.3%     +0.36C No snow drought
    
    DA2    CR2MET   Drought 1 (2010-2019)           -44.9%    -53.9%     +0.08C Dry snow drought
    DA2    CR2MET   Drought 2 (2013-2019)           -42.4%    -55.0%     +0.18C Dry snow drought
    DA2    CR2MET   Drought 3 (2015-2019)           -41.8%    -53.5%     +0.27C Dry snow drought
    
    DA3    CR2MET   Drought 1 (2010-2019)           -40.8%    -41.8%     +0.11C Dry snow drought
    DA3    CR2MET   Drought 2 (2013-2019)           -39.6%    -44.3%     +0.24C Dry snow drought
    DA3    CR2MET   Drought 3 (2015-2019)           -39.0%    -42.6%     +0.36C Compound (dry + warm)
    
    WA1    CR2MET   Drought 1 (2010-2019)           -25.2%    -17.7%     +0.15C Dry snow drought
    WA1    CR2MET   Drought 2 (2013-2019)           -24.1%    -18.2%     +0.25C Dry snow drought
    WA1    CR2MET   Drought 3 (2015-2019)           -25.1%    -18.3%     +0.29C Dry snow drought
    
    WA2    CR2MET   Drought 1 (2010-2019)            -5.0%     +0.5%     +0.20C No snow drought
    WA2    CR2MET   Drought 2 (2013-2019)            -6.0%     +1.0%     +0.28C No snow drought
    WA2    CR2MET   Drought 3 (2015-2019)           -10.0%     -0.7%     +0.26C No snow drought
    
    WA3    CR2MET   Drought 1 (2010-2019)            +3.8%     +nan%      +nanC No snow drought
    WA3    CR2MET   Drought 2 (2013-2019)            -0.6%     +nan%      +nanC No snow drought
    WA3    CR2MET   Drought 3 (2015-2019)            -3.6%     +nan%      +nanC No snow drought
    
    WA4    CR2MET   Drought 1 (2010-2019)            +3.2%    +31.1%     +0.41C No snow drought
    WA4    CR2MET   Drought 2 (2013-2019)            -0.4%    +32.1%     +0.51C No snow drought
    WA4    CR2MET   Drought 3 (2015-2019)            -4.0%    +23.9%     +0.49C No snow drought
    
    WA5    CR2MET   Drought 1 (2010-2019)            +2.6%     +nan%      +nanC No snow drought
    WA5    CR2MET   Drought 2 (2013-2019)            -1.6%     +nan%      +nanC No snow drought
    WA5    CR2MET   Drought 3 (2015-2019)            -3.9%     +nan%      +nanC No snow drought
    
    WA6    CR2MET   Drought 1 (2010-2019)            +2.0%    +19.0%     +0.25C No snow drought
    WA6    CR2MET   Drought 2 (2013-2019)            -1.7%    +23.9%     +0.38C No snow drought
    WA6    CR2MET   Drought 3 (2015-2019)            -5.2%    +17.7%     +0.38C No snow drought
    
    OT3    ERA5     Drought 1 (2010-2019)            -6.0%    -14.4%     +0.22C No snow drought
    OT3    ERA5     Drought 2 (2013-2019)           -11.4%     +8.0%     +0.22C Dry snow drought
    OT3    ERA5     Drought 3 (2015-2019)           -10.0%     -1.9%     +0.32C Warm snow drought
    
    DA1    ERA5     Drought 1 (2010-2019)            +3.2%    -27.0%     +0.15C No snow drought
    DA1    ERA5     Drought 2 (2013-2019)            +7.0%    -23.1%     +0.24C No snow drought
    DA1    ERA5     Drought 3 (2015-2019)           +14.7%     -9.3%     +0.36C No snow drought
    
    DA2    ERA5     Drought 1 (2010-2019)           -27.4%    -53.9%     +0.08C Dry snow drought
    DA2    ERA5     Drought 2 (2013-2019)           -24.3%    -55.0%     +0.18C Dry snow drought
    DA2    ERA5     Drought 3 (2015-2019)           -24.2%    -53.5%     +0.27C Dry snow drought
    
    DA3    ERA5     Drought 1 (2010-2019)           -28.1%    -41.8%     +0.11C Dry snow drought
    DA3    ERA5     Drought 2 (2013-2019)           -26.7%    -44.3%     +0.24C Dry snow drought
    DA3    ERA5     Drought 3 (2015-2019)           -25.7%    -42.6%     +0.36C Compound (dry + warm)
    
    WA1    ERA5     Drought 1 (2010-2019)           -21.8%    -17.7%     +0.15C Dry snow drought
    WA1    ERA5     Drought 2 (2013-2019)           -20.1%    -18.2%     +0.25C Dry snow drought
    WA1    ERA5     Drought 3 (2015-2019)           -21.2%    -18.3%     +0.29C Dry snow drought
    
    WA2    ERA5     Drought 1 (2010-2019)           -10.2%     +0.5%     +0.20C Dry snow drought
    WA2    ERA5     Drought 2 (2013-2019)           -10.9%     +1.0%     +0.28C Dry snow drought
    WA2    ERA5     Drought 3 (2015-2019)           -13.6%     -0.7%     +0.26C Dry snow drought
    
    WA3    ERA5     Drought 1 (2010-2019)            -0.6%     +nan%      +nanC No snow drought
    WA3    ERA5     Drought 2 (2013-2019)            -3.6%     +nan%      +nanC No snow drought
    WA3    ERA5     Drought 3 (2015-2019)            -5.2%     +nan%      +nanC No snow drought
    
    WA4    ERA5     Drought 1 (2010-2019)            -1.1%    +31.1%     +0.41C No snow drought
    WA4    ERA5     Drought 2 (2013-2019)            -4.8%    +32.1%     +0.51C No snow drought
    WA4    ERA5     Drought 3 (2015-2019)            -7.6%    +23.9%     +0.49C No snow drought
    
    WA5    ERA5     Drought 1 (2010-2019)            -1.1%     +nan%      +nanC No snow drought
    WA5    ERA5     Drought 2 (2013-2019)            -5.3%     +nan%      +nanC No snow drought
    WA5    ERA5     Drought 3 (2015-2019)            -7.6%     +nan%      +nanC No snow drought
    
    WA6    ERA5     Drought 1 (2010-2019)            +1.2%    +19.0%     +0.25C No snow drought
    WA6    ERA5     Drought 2 (2013-2019)            -3.5%    +23.9%     +0.38C No snow drought
    WA6    ERA5     Drought 3 (2015-2019)            -8.0%    +17.7%     +0.38C No snow drought
    
    OT3    CRU      Drought 1 (2010-2019)            -9.8%    -14.4%     +0.22C No snow drought
    OT3    CRU      Drought 2 (2013-2019)           -22.8%     +8.0%     +0.22C Dry snow drought
    OT3    CRU      Drought 3 (2015-2019)           -21.1%     -1.9%     +0.32C Warm snow drought
    
    DA1    CRU      Drought 1 (2010-2019)            +8.9%    -27.0%     +0.15C No snow drought
    DA1    CRU      Drought 2 (2013-2019)           +13.3%    -23.1%     +0.24C No snow drought
    DA1    CRU      Drought 3 (2015-2019)           +17.1%     -9.3%     +0.36C No snow drought
    
    DA2    CRU      Drought 1 (2010-2019)           -39.5%    -53.9%     +0.08C Dry snow drought
    DA2    CRU      Drought 2 (2013-2019)           -40.7%    -55.0%     +0.18C Dry snow drought
    DA2    CRU      Drought 3 (2015-2019)           -36.8%    -53.5%     +0.27C Dry snow drought
    
    DA3    CRU      Drought 1 (2010-2019)           -40.3%    -41.8%     +0.11C Dry snow drought
    DA3    CRU      Drought 2 (2013-2019)           -40.3%    -44.3%     +0.24C Dry snow drought
    DA3    CRU      Drought 3 (2015-2019)           -38.6%    -42.6%     +0.36C Compound (dry + warm)
    
    WA1    CRU      Drought 1 (2010-2019)           -27.2%    -17.7%     +0.15C Dry snow drought
    WA1    CRU      Drought 2 (2013-2019)           -27.2%    -18.2%     +0.25C Dry snow drought
    WA1    CRU      Drought 3 (2015-2019)           -29.8%    -18.3%     +0.29C Dry snow drought
    
    WA2    CRU      Drought 1 (2010-2019)           -17.4%     +0.5%     +0.20C Dry snow drought
    WA2    CRU      Drought 2 (2013-2019)           -18.9%     +1.0%     +0.28C Dry snow drought
    WA2    CRU      Drought 3 (2015-2019)           -23.4%     -0.7%     +0.26C Dry snow drought
    
    WA3    CRU      Drought 1 (2010-2019)           -17.4%     +nan%      +nanC Dry snow drought
    WA3    CRU      Drought 2 (2013-2019)           -18.7%     +nan%      +nanC Dry snow drought
    WA3    CRU      Drought 3 (2015-2019)           -19.2%     +nan%      +nanC Dry snow drought
    
    WA4    CRU      Drought 1 (2010-2019)           -15.3%    +31.1%     +0.41C Warm snow drought
    WA4    CRU      Drought 2 (2013-2019)           -15.5%    +32.1%     +0.51C Warm snow drought
    WA4    CRU      Drought 3 (2015-2019)           -18.2%    +23.9%     +0.49C Warm snow drought
    
    WA5    CRU      Drought 1 (2010-2019)           -14.6%     +nan%      +nanC Dry snow drought
    WA5    CRU      Drought 2 (2013-2019)           -14.5%     +nan%      +nanC Dry snow drought
    WA5    CRU      Drought 3 (2015-2019)           -14.5%     +nan%      +nanC Dry snow drought
    
    WA6    CRU      Drought 1 (2010-2019)           -18.5%    +19.0%     +0.25C Dry snow drought
    WA6    CRU      Drought 2 (2013-2019)           -19.4%    +23.9%     +0.38C Warm snow drought
    WA6    CRU      Drought 3 (2015-2019)           -18.8%    +17.7%     +0.38C Warm snow drought
    
    Consensus classification (majority vote across 3 datasets):
    OT3    Drought 1 (2010-2019)     No snow drought (3/3 datasets)
    OT3    Drought 2 (2013-2019)     Dry snow drought (3/3 datasets)
    OT3    Drought 3 (2015-2019)     Warm snow drought (3/3 datasets)
    DA1    Drought 1 (2010-2019)     No snow drought (3/3 datasets)
    DA1    Drought 2 (2013-2019)     No snow drought (3/3 datasets)
    DA1    Drought 3 (2015-2019)     No snow drought (3/3 datasets)
    DA2    Drought 1 (2010-2019)     Dry snow drought (3/3 datasets)
    DA2    Drought 2 (2013-2019)     Dry snow drought (3/3 datasets)
    DA2    Drought 3 (2015-2019)     Dry snow drought (3/3 datasets)
    DA3    Drought 1 (2010-2019)     Dry snow drought (3/3 datasets)
    DA3    Drought 2 (2013-2019)     Dry snow drought (3/3 datasets)
    DA3    Drought 3 (2015-2019)     Compound (dry + warm) (3/3 datasets)
    WA1    Drought 1 (2010-2019)     Dry snow drought (3/3 datasets)
    WA1    Drought 2 (2013-2019)     Dry snow drought (3/3 datasets)
    WA1    Drought 3 (2015-2019)     Dry snow drought (3/3 datasets)
    WA2    Drought 1 (2010-2019)     Dry snow drought (2/3 datasets)
    WA2    Drought 2 (2013-2019)     Dry snow drought (2/3 datasets)
    WA2    Drought 3 (2015-2019)     Dry snow drought (2/3 datasets)
    WA3    Drought 1 (2010-2019)     No snow drought (2/3 datasets)
    WA3    Drought 2 (2013-2019)     No snow drought (2/3 datasets)
    WA3    Drought 3 (2015-2019)     No snow drought (2/3 datasets)
    WA4    Drought 1 (2010-2019)     No snow drought (2/3 datasets)
    WA4    Drought 2 (2013-2019)     No snow drought (2/3 datasets)
    WA4    Drought 3 (2015-2019)     No snow drought (2/3 datasets)
    WA5    Drought 1 (2010-2019)     No snow drought (2/3 datasets)
    WA5    Drought 2 (2013-2019)     No snow drought (2/3 datasets)
    WA5    Drought 3 (2015-2019)     No snow drought (2/3 datasets)
    WA6    Drought 1 (2010-2019)     No snow drought (2/3 datasets)
    WA6    Drought 2 (2013-2019)     No snow drought (2/3 datasets)
    WA6    Drought 3 (2015-2019)     No snow drought (2/3 datasets)


## IV. Climate driver analysis

Compares temperature, precipitation, and PET anomalies during each drought period (all four definitions) to identify which driver dominates by cluster.


    
![png](05_megadrought_analysis_files/05_megadrought_analysis_11_0.png)
    


## Becca's ideas: recession coefficient, routing, and aridity

## Addressing Becca's ideas: recession coefficient & routing

Becca's suggestion: estimate a recession coefficient from the falling
limb of the CAMELS hydrograph for each basin, to (1) improve estimates
of how much water actually reaches streams, and (2) understand basin
storage dynamics -- how long water takes to move through other stores.
Also: contextualize glacier importance against basin aridity.

    Loading daily streamflow and precipitation...


    Q daily:    (7305, 520)
    Prec daily: (7305, 520)
    Computing recession coefficients for all gauges...


    Recession coefficients computed: 41 gauges
    Median k across all gauges: 0.0520 day-1
    Median k by cluster:
    cluster
    DA1    0.0353
    DA2    0.0485
    DA3    0.0514
    OT3    0.0248
    WA1    0.0557
    WA2    0.0874
    WA4    0.0566
    WA6    0.0979


    Correlations between computed k and CAMELS-CL proxy metrics:
    
      k vs Baseflow index (expect: k neg corr): r=-0.783  p=1.998e-04  ***
      k vs Slope FDC (expect: k pos corr)     : r=+0.548  p=2.283e-02  *
      k vs Q5 low flow (expect: k neg corr)   : r=-0.095  p=7.170e-01  ns
      k vs Half-flow date (expect: k neg corr): r=-0.082  p=6.798e-01  ns



    
![png](05_megadrought_analysis_files/05_megadrought_analysis_15_1.png)
    


    Recession coefficient and proxy metrics by cluster:
    Cluster k_median   BFI      slope_fdc  hfd_mean   n
    -------------------------------------------------------
    OT3        0.0248    0.853      0.732      185.8   2
    DA1        0.0353    0.872      1.248      176.3   6
    DA2        0.0485    0.760      2.100      236.3   3
    DA3        0.0514    0.743      2.072      230.1   5
    WA1        0.0557    0.685      3.089      130.5   6
    WA2        0.0874    0.791      1.696      161.9  12
    WA4        0.0566      nan        nan      191.6   4
    WA6        0.0979    0.596      2.118      151.2   3


**Note:** the regression cell below reads `per_basin_regression_CR2MET.csv` from `04_regression_analysis.ipynb`'s `REG_DIR` (columns `b_glacier`, `ci_lo_glacier`, `ci_hi_glacier`, `sig`, `r2`). If the file is not there, the cell prints a message and skips the regression panels. The lag panel is skipped unless a `lag_results_CR2MET.csv` exists in `REG_DIR/lag_analysis`.

    Regression results loaded: 41 basins
    Lag results not found -- skipping lag panel
    Key correlations with recession coefficient k:
    
      k vs beta_glacier (regression coef)     : r=-0.069  p=6.667e-01  ns
      k vs Per-basin R2                       : r=+0.097  p=5.459e-01  ns
      k vs Glacier % of basin                 : r=-0.005  p=9.746e-01  ns
      k vs Glacier area (km2)                 : r=-0.204  p=2.005e-01  ns



    
![png](05_megadrought_analysis_files/05_megadrought_analysis_17_1.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/megadrought_analysis/final_basin_set/recession_coefficients_all_basins.csv


## Becca's routing idea: route glacier melt through basin storage before computing fraction

Applies each basin's recession coefficient k to shift glacier melt
forward in time (exponential decay kernel) before dividing by observed
Q. **Framing note (Becca):** this does NOT imply all glacier melt
reaches streamflow. Storage, evaporation, and deep groundwater loss are
not accounted for -- the routed fraction is a timing index, not a water
balance closure.

    Recession coefficients loaded: 41 basins
    Cluster median k used as fallback: {'OT3': 0.025, 'DA1': 0.035, 'DA2': 0.049, 'DA3': 0.051, 'WA1': 0.056, 'WA2': 0.087, 'WA3': 0.05, 'WA4': 0.057, 'WA6': 0.098}
    Computing routed glacier fractions for all basins...


    Routed fraction records: 123
    
    Impact of routing on glacier fraction (CR2MET, cluster means):
    Cluster k      Ann raw%  Ann rout%  Diff   Mar raw%  Mar rout%  Diff
    ---------------------------------------------------------------------------
    OT3    0.025      2.71       2.86  +0.15      6.89       7.09  +0.20
    DA1    0.035      5.62       5.51  -0.12     14.35      16.52  +2.18
    DA2    0.049      8.02       8.01  -0.01     21.07      23.88  +2.81
    DA3    0.051      5.67       5.66  -0.01     17.59      18.91  +1.31
    WA1    0.056      1.23       1.23  -0.00      9.57       9.76  +0.19
    WA2    0.087      2.39       2.39  -0.00      6.57       6.67  +0.10
    WA4    0.057     14.53      14.50  -0.03     18.14      18.86  +0.72
    WA6    0.098     10.23      10.24  +0.01     10.84      11.45  +0.61
    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/megadrought_analysis/final_basin_set/glacier_fractions_routed.csv
    
    FRAMING NOTE (Becca): routed fractions improve the TIMING of the comparison
    only. They do NOT imply all glacier melt reaches the stream -- storage,
    deep groundwater loss, and evaporation are not accounted for.


## Spatial map: annual fraction, drought amplification, and recession k

Three-panel Chile-wide map (annual glacier fraction, drought
amplification factor, recession coefficient k), plus a table of the
20 most drought-amplified basins nationally.


    
![png](05_megadrought_analysis_files/05_megadrought_analysis_21_0.png)
    


    Top 20 most drought-amplified basins (CR2MET, 2010-2019 vs baseline):
      5722002    Rio Mapocho En Los Almendros        amp=2.29x  ann_frac=3.7%  cluster=DA2  lat=-33.2S
      3820003    Rio Huasco En Santa Juana           amp=2.26x  ann_frac=18.2%  cluster=DA1  lat=-29.1S
      5410002    Rio Aconcagua En Chacabuquito       amp=2.03x  ann_frac=6.5%  cluster=DA2  lat=-33.0S
      3404001    Rio Jorquera En Vertedero           amp=1.90x  ann_frac=9.3%  cluster=DA1  lat=-27.9S
      8394001    Rio Biobio En Desembocadura         amp=1.87x  ann_frac=0.9%  cluster=WA1  lat=-37.9S
      7123001    Rio Mataquito En Licanten           amp=1.72x  ann_frac=0.4%  cluster=DA3  lat=-35.3S
      4503001    Rio Hurtado En Angostura De Pangue  amp=1.70x  ann_frac=0.9%  cluster=DA1  lat=-30.5S
      5710001    Rio Maipo En El Manzano             amp=1.70x  ann_frac=13.8%  cluster=DA2  lat=-33.7S
      4323001    Rio Elqui En Almendral              amp=1.67x  ann_frac=1.1%  cluster=DA1  lat=-30.1S
      6013001    Rio Claro En Hacienda Las Nieves    amp=1.61x  ann_frac=0.4%  cluster=DA3  lat=-34.6S
      6028001    Rio Tinguiririca Bajo Los Briones   amp=1.61x  ann_frac=6.0%  cluster=DA3  lat=-34.8S
      6006001    Rio Pangal En Pangal                amp=1.50x  ann_frac=14.9%  cluster=DA3  lat=-34.2S
      6003001    Rio Cachapoal 5 Km. Aguas Abajo Jun amp=1.45x  ann_frac=6.8%  cluster=DA3  lat=-34.5S
      7383001    Rio Maule En Forel                  amp=1.32x  ann_frac=0.9%  cluster=WA1  lat=-36.0S
      9437002    Rio Tolten En Teodoro Schmidt       amp=1.25x  ann_frac=2.1%  cluster=WA1  lat=-39.0S
      8141001    Rio Itata En Coelemu                amp=1.24x  ann_frac=0.8%  cluster=WA1  lat=-36.8S
      11143001   Rio Cisnes Antes Junta Rio Moro     amp=1.19x  ann_frac=0.5%  cluster=WA2  lat=-44.5S
      11342001   Rio Aysen En Puerto Aysen           amp=1.14x  ann_frac=2.9%  cluster=WA2  lat=-45.7S
      10414001   Rio Maullin En Las Quemas           amp=1.12x  ann_frac=0.3%  cluster=WA2  lat=-41.1S
      10122003   Rio Calle Calle En Pupunahue        amp=1.11x  ann_frac=1.4%  cluster=WA1  lat=-39.7S


## Basin aridity analysis (Becca)

Aridity index (PET/P) characterizes how water-limited a basin is. In
more arid basins, glaciers should be proportionally more important as a
water source since there are fewer alternatives. Uses
`aridity_cr2met_1979_2010` from CAMELS-CL catchment attributes.

    Aridity analysis dataset: 41 basins
    Aridity index by cluster (CR2MET 1979-2010):
             median   min    max
    cluster                     
    DA1        5.02  3.71  10.51
    DA2        1.30  0.75   1.45
    DA3        0.48  0.43   0.81
    OT3        2.06  2.02   2.10
    WA1        0.57  0.37   0.87
    WA2        0.42  0.28   0.88
    WA4        0.80  0.66   0.87
    WA6        0.81  0.63   0.88



    
![png](05_megadrought_analysis_files/05_megadrought_analysis_23_1.png)
    


    Correlation of aridity with glacier importance metrics:
    
    Aridity vs annual glacier fraction:
      Raw aridity:     r=+0.094  p=5.581e-01  ns
      Log10 aridity:   r=+0.086  p=5.926e-01  ns
    
    Aridity vs February glacier fraction:
      Raw aridity:     r=+0.527  p=3.946e-04  ***
      Log10 aridity:   r=+0.368  p=1.804e-02  *
    
    Aridity vs drought amplification factor:
      Raw aridity:     r=+0.260  p=1.011e-01  ns
      Log10 aridity:   r=+0.215  p=1.779e-01  ns
    
    Aridity vs beta_glacier (regression coef):
      Raw aridity:     r=-0.089  p=5.816e-01  ns
      Log10 aridity:   r=-0.026  p=8.725e-01  ns
    
    Median glacier fraction by aridity class:
                         mean_ann_frac       feb_frac       amp_factor      
                                median count   median count     median count
    aridity_class                                                           
    <0.5\n(very humid)            3.29    13    13.02    13       1.10    13
    0.5-1.0\n(humid)              0.79    18     8.69    18       1.04    18
    1.0-2.0\n(semi-arid)          5.13     2    19.56     2       2.16     2
    2.0-5.0\n(arid)               1.15     5    10.05     5       0.95     5
    >5.0\n(hyper-arid)            9.34     3    56.17     3       1.90     3



    
![png](05_megadrought_analysis_files/05_megadrought_analysis_24_1.png)
    


    Computing seasonal aridity by gauge...
    Seasonal aridity merged: 41 gauges
    Seasonal aridity by cluster:
    Cluster Ann aridity  Summer aridity  Winter aridity  Summer precip(mm)
    -----------------------------------------------------------------
    OT3            2.06            1.14            9.21           255.0
    DA1            5.02           21.27            3.76            15.3
    DA2            1.30           12.30            0.36            23.6
    DA3            0.48            7.49            0.10            42.6
    WA1            0.57            3.06            0.12           159.3
    WA2            0.42            1.21            0.09           307.4
    WA4            0.80            1.12            0.22           240.7
    WA6            0.81            1.11            0.18           241.1
    
    Does summer aridity predict glacier fraction better than annual?
      Annual aridity           : r=+0.086  p=5.926e-01
      Summer aridity DJF       : r=-0.007  p=9.664e-01


### Long-term aridity trend (OGGM lista files, 1901/1960/1979-2019)

CAMELS-CL only covers 2000-2019 -- too short for trend detection. Uses
glacier-location temperature/precipitation from OGGM's `lista_temp.csv`
/ `lista_prec.csv` (CR2MET back to 1960, ERA5 to 1979, CRU to 1901) with
a Hamon PET proxy, to test whether summer aridity at glacier elevations
shows a genuine long-term trend.

**Result:** WA1 glacier-elevation summer warming is +0.9 to +1.2C since
1960, robust across all three datasets (temperature-driven, not
precipitation-driven -- summer precip shows no significant trend in any
dataset). Suggestive but not fully robust evidence of increasing summer
aridity in WA2 and Patagonia (WA3-WA4), particularly in CR2MET/CRU. WA1
itself shows no significant trend in the aridity *ratio*, despite the
clear warming, because both terms move together in a way that keeps the
ratio's trend within noise over this window.

    Lista coverage (check the end year is about 2019-2021 for each product):
      CR2MET: 1960-2021
      ERA5: 1979-2019
      CRU: 1901-2019


    
    Long-term records: 984
      CR2MET: 1979-2019 (41 years)
      ERA5: 1979-2019 (41 years)
      CRU: 1979-2019 (41 years)
    
    Trend 1979-2019 (per decade) and change 2010-2019 vs 1980-2009, by cluster and product
    T in C; P and aridity in % of the mean. Trend p from linear regression, change p from Mann-Whitney.
    ============================================================================================
    
    Annual P (%)
    Cluster                     CR2MET                       ERA5                        CRU
    OT3        -0.74ns /dec   -1.0ns     -0.56ns /dec   -1.1ns     +0.94ns /dec   +0.5ns 
    DA1        -5.01ns /dec   -6.8ns     -3.19ns /dec   -3.9ns     -5.14ns /dec   +1.8ns 
    DA2       -15.34** /dec  -40.5**     -8.57*  /dec  -24.2*      -8.85ns /dec  -31.9*  
    DA3       -14.21** /dec  -34.3**     -9.81*  /dec  -24.3*     -10.54*  /dec  -30.9*  
    WA1        -8.37** /dec  -20.6**     -5.22*  /dec  -13.5*      -7.16** /dec  -19.6** 
    WA2        -3.57*  /dec   -7.1ns     -0.30ns /dec   -1.2ns     -4.15*  /dec  -11.9*  
    WA4        -1.13ns /dec   +0.8ns     +1.50ns /dec   +5.4ns     -4.39** /dec   -9.8*  
    WA6        -0.33ns /dec   +1.8ns     +1.49ns /dec   +5.3*      -2.70*  /dec   -9.6*  
    
    Winter P (JJA) (%)
    Cluster                     CR2MET                       ERA5                        CRU
    OT3        +2.04ns /dec   -4.8ns     +8.75ns /dec  -10.7ns     -1.98ns /dec   -4.8ns 
    DA1       -14.79ns /dec  -33.4ns     -7.24ns /dec  -18.7ns    -10.71ns /dec  -17.7ns 
    DA2       -16.10*  /dec  -48.5**    -12.10ns /dec  -38.1*     -10.81ns /dec  -45.2*  
    DA3       -12.95*  /dec  -38.2**    -10.56ns /dec  -32.0*     -10.81ns /dec  -40.7** 
    WA1        -4.44ns /dec  -16.4ns     -2.33ns /dec  -10.9ns     -3.28ns /dec  -15.8ns 
    WA2        +0.27ns /dec   +3.9ns     +3.43ns /dec   +8.9ns     +0.50ns /dec   -0.9ns 
    WA4        +0.75ns /dec  +13.8ns     +3.63ns /dec  +16.4*      -3.46ns /dec   -1.0ns 
    WA6        +2.09ns /dec  +13.3ns     +4.26ns /dec  +17.1*      +1.35ns /dec   +7.2ns 
    
    Annual T (C)
    Cluster                     CR2MET                       ERA5                        CRU
    OT3        +0.07ns /dec   +0.2*      +0.38***/dec   +0.8***    -0.05ns /dec   +0.0ns 
    DA1        +0.11*  /dec   +0.3*      +0.14ns /dec   +0.3ns     +0.13*  /dec   +0.2ns 
    DA2        +0.21***/dec   +0.5**     +0.28***/dec   +0.4ns     +0.17***/dec   +0.4** 
    DA3        +0.22***/dec   +0.5**     +0.29***/dec   +0.3ns     +0.17***/dec   +0.4*  
    WA1        +0.07ns /dec   +0.2ns     +0.11*  /dec   +0.3ns     +0.12** /dec   +0.3** 
    WA2        +0.02ns /dec   +0.1ns     +0.13*  /dec   +0.5**     +0.11*  /dec   +0.3** 
    WA4        +0.05ns /dec   +0.2ns     +0.20** /dec   +0.6***    +0.10ns /dec   +0.3*  
    WA6        +0.03ns /dec   +0.1ns     +0.12*  /dec   +0.4*      +0.09ns /dec   +0.3*  
    
    Aridity PET/P (%)
    Cluster                     CR2MET                       ERA5                        CRU
    OT3        -0.81ns /dec   +0.1ns     -0.34ns /dec   +2.1ns     -7.27ns /dec   -3.3ns 
    DA1        +1.83ns /dec   -0.3ns     -1.33ns /dec   -1.8ns     +3.85ns /dec   -5.4ns 
    DA2       +16.12** /dec  +58.6***    +9.78*  /dec  +30.9**    +10.85*  /dec  +42.8*  
    DA3       +15.96** /dec  +48.7**    +11.21** /dec  +29.3*     +11.50*  /dec  +37.8*  
    WA1        +8.47** /dec  +23.0**     +5.21ns /dec  +12.7*      +7.71*  /dec  +22.6** 
    WA2        +4.24*  /dec   +9.2ns     +1.35ns /dec   +4.4ns     +5.27*  /dec  +15.1** 
    WA4        +1.66ns /dec   +1.2ns     -0.18ns /dec   -1.3ns     +5.31** /dec  +13.0*  
    WA6        +0.64ns /dec   -0.8ns     -0.69ns /dec   -3.0ns     +3.42*  /dec  +12.4*  
    
    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/megadrought_analysis/final_basin_set/longterm_climate_lista_1979_2019.csv and longterm_climate_trends_1979_2019.csv


## Noah's ideas: OGGM melt trend, mass-balance test, and replication check

### Does OGGM show increasing glacier melt over 2000-2019? (all clusters)

Generalized from an earlier WA1-only version: tests every cluster (not
just WA1) for a trend in annual glacier melt volume, to see whether the
long-term glacier-elevation warming found above (Section: long-term
aridity trend) translates into a detectable OGGM melt trend within the
shorter 2000-2019 study period, anywhere in Chile.

    Annual glacier melt trend 2000-2019 (OGGM), by cluster and dataset
    ================================================================================
    Cluster Dataset  Slope (m3/yr2)  r      p        Sig
    --------------------------------------------------------------------------------
    OT3    CR2MET             -6518 -0.044   0.8524 ns  (n=2 gauges)
    OT3    ERA5              +38825 +0.406   0.0755 ns  (n=2 gauges)
    OT3    CRU               +27621 +0.360   0.1191 ns  (n=2 gauges)
    DA1    CR2MET           +698240 +0.618   0.0037 **  (n=6 gauges)
    DA1    ERA5            +1191201 +0.415   0.0692 ns  (n=6 gauges)
    DA1    CRU              +469120 +0.279   0.2344 ns  (n=6 gauges)
    DA2    CR2MET          +7347584 +0.570   0.0087 **  (n=3 gauges)
    DA2    ERA5            -1391589 -0.052   0.8273 ns  (n=3 gauges)
    DA2    CRU             +6762275 +0.631   0.0029 **  (n=3 gauges)
    DA3    CR2MET          +1373705 +0.387   0.0918 ns  (n=5 gauges)
    DA3    ERA5            -2910961 -0.313   0.1785 ns  (n=5 gauges)
    DA3    CRU              +263545 +0.171   0.4712 ns  (n=5 gauges)
    WA1    CR2MET          +4661441 +0.383   0.0958 ns  (n=6 gauges)
    WA1    ERA5            +5853755 +0.410   0.0728 ns  (n=6 gauges)
    WA1    CRU             +2556626 +0.534   0.0153 *  (n=6 gauges)
    WA2    CR2MET          +3805011 +0.079   0.7410 ns  (n=12 gauges)
    WA2    ERA5           +19225051 +0.264   0.2615 ns  (n=12 gauges)
    WA2    CRU             +4634100 +0.297   0.2029 ns  (n=12 gauges)
    WA4    CR2MET         +74428268 +0.353   0.1274 ns  (n=4 gauges)
    WA4    ERA5          +257718068 +0.414   0.0693 ns  (n=4 gauges)
    WA4    CRU            +46345566 +0.531   0.0160 *  (n=4 gauges)
    WA6    CR2MET         +24423273 +0.472   0.0357 *  (n=3 gauges)
    WA6    ERA5           +71686190 +0.496   0.0263 *  (n=3 gauges)
    WA6    CRU            +16346146 +0.607   0.0045 **  (n=3 gauges)
    
    Clusters with a significant melt trend in at least one dataset:
    ['DA1' 'DA2' 'WA1' 'WA4' 'WA6']


**Reflection:** whether or not any individual cluster shows a
significant OGGM melt trend over this shorter window, the broader point
holds: even without a clearly accelerating melt signal, glaciers can
still provide real hydrological stability during drought simply because
melt stays comparatively stable while precipitation-driven streamflow
collapses. The longer-term risk isn't necessarily a dramatic near-term
melt acceleration -- it's that glaciers eventually lose enough mass to
no longer sustain even current melt rates (the peak water problem). See
the mass-balance "bank account" test below for the more direct test of
this hypothesis.

### Mass balance trend vs. runoff trend -- the "bank account" test

SMB from `mb.csv` (OGGM calibrated, mm w.e./yr per glacier per year),
aggregated to basin level via area-weighted mean.

    Computing annual melt, precip-on-glacier, and Q per basin...


    Trend records: 111 (37 basins)
    
    Median annual trend (%/yr) by cluster -- CR2MET (sig% = fraction basins p<0.05)
    ====================================================================================================
    Cluster n    Melt %/yr  sig%    Precip %/yr sig%    Runoff %/yr sig%    Q %/yr   sig%  
    ----------------------------------------------------------------------------------------------------
    OT3       1      -0.25     0%        -0.45     0%        -0.26     0%     -1.00   100%
    DA1       6      +0.28     0%        -0.68     0%        +0.19     0%     +1.06    17%
    DA2       3      +1.30     0%        -0.89     0%        +1.19     0%     -5.12   100%
    DA3       5      +0.10    40%        -2.20     0%        -0.16    40%     -4.41   100%
    WA1       6      +0.33     0%        -1.64     0%        -0.12     0%     -2.04    33%
    WA2      10      -0.59     0%        -1.39    10%        -0.81    30%     -1.47    30%
    WA4       3      +0.08     0%        +0.28     0%        +0.14     0%     +0.88     0%
    WA6       3      +0.55    33%        +0.02     0%        +0.11    67%     +2.00     0%
    
    INTERPRETATION: Melt %/yr > 0 significant = melt on glaciers increasing. Runoff
    %/yr near 0 despite melt trending up = "draining the bank account" pattern.


### Supporting evidence: melt/precip-on-glacier trend table (Noah)

The per-cluster trend table below is the evidence base for the
mass-balance "bank account" classification just above -- it shows,
per cluster, the median annual trend (%/yr) and significance share for
ice melt, precip-on-glacier, total glacier runoff, and streamflow.

    Loading per-glacier SMB (mb.csv) across all clusters/datasets...


      CR2MET: 13038 glaciers with SMB
      ERA5: 13070 glaciers with SMB
      CRU: 13014 glaciers with SMB
    Computing basin-level annual SMB (area-weighted)...
    SMB trend records: 123 (41 basins)
    
    SMB trend vs. glacier runoff trend by cluster -- CR2MET
    ===============================================================================================
    Cluster n    SMB mean   SMB slope   sig%    Runoff %/yr sig%    Pattern
    -----------------------------------------------------------------------------------------------
    OT3       1      -12.2      -11.82     0%        -0.26     0%  MB down, runoff down (declining together)
    DA1       6     -184.7      -33.81    67%        +0.19     0%  BANK ACCOUNT (MB down, runoff flat)
    DA2       3     -364.1      -54.92   100%        +1.19     0%  BANK ACCOUNT (MB down, runoff flat)
    DA3       5     -697.2      -84.48   100%        -0.16    40%  BANK ACCOUNT (MB down, runoff flat)
    WA1       6     -387.9      -68.51   100%        -0.12     0%  BANK ACCOUNT (MB down, runoff flat)
    WA2      10     -247.3      -29.99    40%        -0.81    30%  BANK ACCOUNT (MB down, runoff flat)
    WA4       3     -431.9      -14.67     0%        +0.14     0%  MB down, runoff UP (partial buffering)
    WA6       3     -759.9      -13.79     0%        +0.11    67%  MB down, runoff UP (partial buffering)


## Addressing Noah's ideas, continued: replication check and mass-balance decomposition

(The melt/precip trend table and mass-balance "bank account" test are
above. This continues with a literature replication check and a finer
accumulation-vs-ablation decomposition of the mass-balance trend.)

### Direct replication check -- Ayala et al. framing (Maipo)

Ayala et al. compared period MEANS (2000-2009 vs 2010-2019), not a
continuous linear trend. Reproduces that exact comparison for Rio Maipo
En El Manzano to check consistency with the published "runoff almost
unaltered, sustained by ~10% ice volume loss" finding, plus all of DA2
for context.

    Period-mean comparison (Ayala-style): 2000-2009 vs 2010-2019
    ======================================================================
    Rio Maipo En El Manzano (5710001) -- CR2MET
      Ice melt                base=  349.60M  drought=  375.73M  delta=+7.5%
      Precip on glacier       base=   45.37M  drought=   39.78M  delta=-12.3%
      Total glacier runoff    base=  394.96M  drought=  415.51M  delta=+5.2%
      Q                       base= 4013.22M  drought= 2388.95M  delta=-40.5%
    
    All DA2 basins, individually, for context:
    gauge_id     melt d%   liq d%   runoff d%  Q d%
    -------------------------------------------------------
    5410002         +10.2%   -12.0%      +8.7% -49.2%
    5710001          +7.5%   -12.3%      +5.2% -40.5%
    5722002          +8.9%    -1.7%      +8.2% -57.7%


### Decompose MB trend into accumulation vs. ablation drivers

MB = accumulation (snowfall_on_glacier) - ablation (melt_on_glacier).
Decomposes the CHANGE in MB (2010-2019 vs 2000-2009) into how much is
explained by declining accumulation vs. increasing ablation, using the
same counterfactual approach as the Q-decline-vs-melt-change
decomposition above.

    Extracting annual snowfall_on_glacier and melt_on_glacier per basin (CR2MET)...


    Extracted for 41 basin records
    
    MB change decomposition by cluster (2010-2019 vs 2000-2009), worsening-MB basins, medians
    Shares only where |MB change| >= 10% of baseline MB (n_share)
    ================================================================================
    Cluster n   Snow d%   Melt d%   n_share  % less accum  % more ablat
    --------------------------------------------------------------------------------
    OT3      2     -8.1%    +12.0%        2         54.4%         45.6%
    DA1      6    -16.3%    +18.0%        6         56.2%         43.8%
    DA2      3    -44.6%    +20.9%        3         67.5%         32.5%
    DA3      5    -42.4%     +2.6%        5         94.1%          5.9%
    WA1      6    -24.4%     +4.0%        6         83.5%         16.5%
    WA2     11    -10.8%     +3.8%        9         76.2%         23.8%
    WA4      3     +4.7%     +4.3%        2         54.3%         45.7%
    WA6      2     -0.7%     +5.6%        2         16.6%         83.4%


## Sanity checks (kept for reference, not part of the main analysis flow)

The two cells below (mu_star comparison, seasonal-definition test) are
useful methodological sanity checks but don't feed into the drought/
recession/aridity/lag narrative above -- kept at the end for reference.

## Ale's question: mu_star (degree-day factor) comparison across datasets and clusters

    Loading mu_star_glacierwide for all clusters and datasets...
    (This will take a few minutes -- reading one JSON per glacier)
    
      CR2MET OT3: median mu* = 528.74 mm C-1 month-1 (n=34 glaciers)


      CR2MET DA1: median mu* = 442.50 mm C-1 month-1 (n=422 glaciers)
      CR2MET DA2: median mu* = 106.33 mm C-1 month-1 (n=200 glaciers)


      CR2MET DA3: median mu* = 50.70 mm C-1 month-1 (n=410 glaciers)


      CR2MET WA1: median mu* = 33.68 mm C-1 month-1 (n=672 glaciers)


      CR2MET WA2: median mu* = 56.81 mm C-1 month-1 (n=2919 glaciers)
      CR2MET WA3: median mu* = 91.94 mm C-1 month-1 (n=436 glaciers)


      CR2MET WA4: median mu* = 70.08 mm C-1 month-1 (n=4680 glaciers)


      CR2MET WA5: median mu* = 103.06 mm C-1 month-1 (n=700 glaciers)


      CR2MET WA6: median mu* = 84.08 mm C-1 month-1 (n=2604 glaciers)
    
      ERA5 OT3: median mu* = 558.27 mm C-1 month-1 (n=34 glaciers)
      ERA5 DA1: median mu* = 522.70 mm C-1 month-1 (n=422 glaciers)


      ERA5 DA2: median mu* = 541.26 mm C-1 month-1 (n=200 glaciers)
      ERA5 DA3: median mu* = 178.54 mm C-1 month-1 (n=410 glaciers)


      ERA5 WA1: median mu* = 49.74 mm C-1 month-1 (n=672 glaciers)


      ERA5 WA2: median mu* = 97.95 mm C-1 month-1 (n=2918 glaciers)


      ERA5 WA3: median mu* = 301.31 mm C-1 month-1 (n=436 glaciers)


      ERA5 WA4: median mu* = 150.96 mm C-1 month-1 (n=4699 glaciers)


      ERA5 WA5: median mu* = 184.77 mm C-1 month-1 (n=700 glaciers)


      ERA5 WA6: median mu* = 101.12 mm C-1 month-1 (n=2622 glaciers)
    
      CRU OT3: median mu* = 500.70 mm C-1 month-1 (n=34 glaciers)


      CRU DA1: median mu* = 439.04 mm C-1 month-1 (n=422 glaciers)
      CRU DA2: median mu* = 188.70 mm C-1 month-1 (n=200 glaciers)


      CRU DA3: median mu* = 35.68 mm C-1 month-1 (n=410 glaciers)


      CRU WA1: median mu* = 16.30 mm C-1 month-1 (n=672 glaciers)


      CRU WA2: median mu* = 27.44 mm C-1 month-1 (n=2917 glaciers)
      CRU WA3: median mu* = 29.55 mm C-1 month-1 (n=436 glaciers)


      CRU WA4: median mu* = 29.14 mm C-1 month-1 (n=4667 glaciers)


      CRU WA5: median mu* = 23.56 mm C-1 month-1 (n=699 glaciers)


      CRU WA6: median mu* = 26.59 mm C-1 month-1 (n=2600 glaciers)
    
    Median mu* (mm C-1 month-1) by cluster and dataset:
    Cluster  CR2MET      ERA5        CRU         ERA5/CR2    CRU/CR2
    -----------------------------------------------------------------
    OT3         528.74      558.27      500.70        1.06  0.95
    DA1         442.50      522.70      439.04        1.18  0.99
    DA2         106.33      541.26      188.70        5.09  1.77
    DA3          50.70      178.54       35.68        3.52  0.70
    WA1          33.68       49.74       16.30        1.48  0.48
    WA2          56.81       97.95       27.44        1.72  0.48
    WA3          91.94      301.31       29.55        3.28  0.32
    WA4          70.08      150.96       29.14        2.15  0.42
    WA5         103.06      184.77       23.56        1.79  0.23
    WA6          84.08      101.12       26.59        1.20  0.32
    
    mu* in daily units (mm d-1 C-1, divide monthly by 30.4):
    Literature range: 3-10 mm d-1 C-1 (Hock, 2003)
    Cluster  CR2MET      ERA5        CRU       
    ----------------------------------------
    OT3         17.393      18.364      16.470
    DA1         14.556      17.194      14.442
    DA2          3.498      17.805       6.207
    DA3          1.668       5.873       1.174
    WA1          1.108       1.636       0.536
    WA2          1.869       3.222       0.903
    WA3          3.024       9.912       0.972
    WA4          2.305       4.966       0.959
    WA5          3.390       6.078       0.775
    WA6          2.766       3.326       0.875


## What is "summer"? Testing seasonal definitions

Compares Annual, Ablation (Oct-Mar), Summer (Feb-Apr), February, and
March glacier fractions. Finding: peak ablation falls somewhere between
March and April, not DJF/JFM -- suggests using **MMA (Mar-Apr-May)** or
similar rather than the conventional DJF definition of summer.

    Seasonal glacier fraction summary -- all basins (CR2MET)
    =================================================================


    Annual (all months) (n=41, 0 above 100%): min=0.01%  median=2.14%  mean=5.28%  max=34.66%
    Ablation (Oct-Mar) (n=41, 0 above 100%): min=0.03%  median=4.92%  mean=8.49%  max=56.32%
    Summer (Feb-Apr) (n=41, 0 above 100%): min=0.05%  median=6.06%  mean=10.40%  max=39.68%


    February (n=41, 0 above 100%): min=0.07%  median=12.70%  mean=17.02%  max=89.17%
    March (n=41, 0 above 100%): min=0.05%  median=8.21%  mean=12.01%  max=50.29%
    
    Cluster medians by season (CR2MET):
    Cluster Annual   Oct-Mar  Feb-Apr  March   
    ----------------------------------------
    OT3    2.7%     5.6%     5.8%     6.9%    
    DA1    2.4%     5.5%     5.6%     7.5%    
    DA2    6.5%     8.3%     15.9%    16.3%   
    DA3    6.0%     7.6%     12.7%    14.1%   


    WA1    1.1%     2.7%     7.5%     8.5%    
    WA2    1.3%     3.0%     4.5%     6.4%    
    WA3    n/a      n/a      n/a      n/a     
    WA4    11.7%    16.5%    15.3%    15.8%   
    WA5    n/a      n/a      n/a      n/a     
    WA6    0.8%     1.7%     1.8%     1.7%    
    


## Summary of findings

**Everything below is from the OLD run (143 nested basins). Rewrite from the new output before citing.**
