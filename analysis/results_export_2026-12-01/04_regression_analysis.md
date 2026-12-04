# 04 — Glacier Melt as a Predictor of Streamflow: Regression Analysis

Merged from `regresion_livneh_experiments.ipynb` and `v2_livneh_regression_analysis.ipynb`.

Answers Ben Livneh's core question: how statistically significant is glacier
melt as a predictor of monthly streamflow, at the basin, regional, and
national level? Also answers Noah's question about small-glacier basins,
and includes the deseasonalized lag analysis that corrected a seasonal
aliasing artifact found in the original WA1 lag estimate.

**Basin set:** this notebook runs on the **final basin set** (**built in `02_final_basin_set.ipynb`,
with results from `03_glacier_streamflow_fraction.ipynb`; see Cell 1**).
**The old basin-set selector (all_glacierized / grouped_main / leaf_only) has been removed, so every
result here comes from one basin set.**

**Methodology notes carried over from source notebooks:**
- Primary metric is R2 (and LMG relative importance) at each spatial scale;
  beta coefficients are secondary/reference only, since predictors are in
  different physical units.
- WA1's originally-reported 5.5-month lag was seasonal aliasing --
  deseasonalized lag = 0 months. Genuine ~1-month lags exist in DA2, WA2,
  WA3, WA4. **(Recheck these on the final basin set after the rerun.)**
- **The final basin set uses geometric nesting (see `02_final_basin_set.ipynb`) instead of
  the old `Camels_jerarquia.shp` field, so `basin_hierarchy_utils.py` is no longer needed.**

## Sections
1. **Basin set (final basins)**
2. Load **final basin set**
3. Load CAMELS climate + build regression dataset
4. National panel regression + LMG relative importance
5. Cluster-level panel regression + LMG
6. Per-basin regression + significance
7. What controls per-basin significance? (WA1 deep dive + all-Chile diagnostic)
8. Noah's question -- small-glacier basins
9. Deseasonalized lag analysis + lag-corrected fractions
10. Figures: R2 across spatial scales, significance maps

## 1. Basin-set selector

    Basin set: final_basin_set


## 2. Load selected basin set

    Final basin set (n=41)
    Basins dropped by the high-fraction check: 0
    Outputs will be saved to: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/regression/final_basin_set


## 3. Load CAMELS climate + build regression dataset

    Loading CAMELS climate variables...
    Precip: (504, 520)  Tmean: (504, 521)  PET: (496, 520)


    CR2MET: 6,816 obs  41 basins
    ERA5: 6,816 obs  41 basins


    CRU: 6,816 obs  41 basins


## 4. National panel regression + LMG relative importance

    National panel regression -- Final basin set (n=41)
    =====================================================================================
    Dataset  n_obs    R2     b_glacier  p_glacier   b_precip   b_temp   b_PET   
    -------------------------------------------------------------------------------------
    CR2MET      6,715  0.380      +2.44    0.00e+00 +2998845.20 +16572037.68 +6343088.15
    ERA5        6,715  0.335      +1.33   2.95e-292 +3091370.97 +13233705.66 +5797639.92
    CRU         6,715  0.374      +4.04    0.00e+00 +3077900.05 +14452020.26 +7122102.93
    
    NOTE: R2 is the primary metric. Beta coefficients are in different
    physical units (glacier runoff in m3, precip in mm) so magnitudes
    are not directly comparable across variables.
    
    CAVEAT ON p_glacier: at national-panel sample sizes (n in the tens
    of thousands), p-values are driven by sample size as much as effect
    size -- a tiny, practically negligible coefficient will still clear
    p<0.05 easily. A significant p here means 'not exactly zero', not
    'a meaningful effect'. LMG% (below) is the more informative metric
    at this scale; the bootstrap-CI significance test in Section 6
    (per-basin, ~200-300 obs each) is where significance testing is
    actually discriminating.


    Computing LMG relative importance (6 predictors -> 720 orderings per dataset)...


    CR2MET: sum of LMG = 0.3798  (R2 = 0.3798)


    ERA5: sum of LMG = 0.3352  (R2 = 0.3352)


    CRU: sum of LMG = 0.3739  (R2 = 0.3739)



    
![png](04_regression_analysis_files/04_regression_analysis_10_4.png)
    


    
    Glacier runoff LMG contribution by dataset:
      CR2MET: LMG=0.1791 (47.2% of total R2)  p_glacier=0.00e+00
      ERA5: LMG=0.1361 (40.6% of total R2)  p_glacier=2.95e-292
      CRU: LMG=0.1701 (45.5% of total R2)  p_glacier=0.00e+00


LMG = Lindeman, Merenda, and Gold

To find each predictor's "fair share" of R², you'd ideally look at how much R² increases when that predictor is added to the model — but that increase depends on what order you add predictors in (a variable added first often looks more important than the same variable added last, because it gets credit for variance it shares with other predictors). LMG's fix is to average that incremental contribution across every possible order predictors could be added in, so no single ordering biases the result. That's why the code loops over all permutations(predictors). For 6 predictors that's 720 orderings, each one refit as a mini-regression at every step.

## 5. Cluster-level panel regression + LMG

    Cluster-level panel regressions -- Final basin set (n=41)
    ===============================================================================================
    Cluster n_obs   n_basins  R2     b_glacier  p_glacier  sig   LMG_glac  LMG%R2 
    -----------------------------------------------------------------------------------------------


    OT3        285         2  0.158      +1.10     0.0979 ns       0.0149    9.4%


    DA1      1,099         6  0.111      +0.67     0.0996 ns       0.0090    8.1%


    DA2        646         3  0.507      +3.62     0.0000 ***      0.3422   67.5%


    DA3        846         5  0.265     +14.11     0.0000 ***      0.0248    9.4%


    WA1        968         6  0.489      +8.30     0.0013 **       0.0265    5.4%


    WA2      1,801        12  0.430     +10.05     0.0000 ***      0.2991   69.6%
    WA3                 too few obs (<30)


    WA4        538         4  0.742      +1.68     0.0000 ***      0.4548   61.3%
    WA5                 too few obs (<30)


    WA6        532         3  0.871      +3.08     0.0000 ***      0.6478   74.4%


    
    Cluster R2 across all three datasets:
    Cluster CR2MET   ERA5     CRU      Mean R2
    ----------------------------------------
    OT3       0.158    0.158    0.196 0.170
    DA1       0.111    0.113    0.112 0.112
    DA2       0.507    0.398    0.501 0.469
    DA3       0.265    0.224    0.265 0.251
    WA1       0.489    0.491    0.497 0.492
    WA2       0.430    0.320    0.452 0.401
    WA3    n/a
    WA4       0.742    0.660    0.741 0.714
    WA5    n/a
    WA6       0.871    0.850    0.851 0.857


### Full LMG breakdown by cluster and dataset

    
    ======================================================================
    DATASET: CR2MET
    ======================================================================
    
    OT3 (Altiplano (OT3))  R2=0.158  n_basins=2  sig=ns
      Glacier runoff       LMG=0.0149  (  9.4% of R2)
      Precipitation        LMG=0.0738  ( 46.6% of R2)
      Temperature          LMG=0.0221  ( 14.0% of R2)
      PET                  LMG=0.0202  ( 12.8% of R2)
      Seasonal (sin)       LMG=0.0109  (  6.9% of R2)
      Seasonal (cos)       LMG=0.0163  ( 10.3% of R2)
    
    DA1 (Dry Andes N (DA1))  R2=0.111  n_basins=6  sig=ns
      Glacier runoff       LMG=0.0090  (  8.1% of R2)
      Precipitation        LMG=0.0009  (  0.8% of R2)
      Temperature          LMG=0.0725  ( 65.4% of R2)
      PET                  LMG=0.0156  ( 14.0% of R2)
      Seasonal (sin)       LMG=0.0046  (  4.1% of R2)
      Seasonal (cos)       LMG=0.0083  (  7.5% of R2)
    
    DA2 (Dry Andes C (DA2))  R2=0.507  n_basins=3  sig=***
      Glacier runoff       LMG=0.3422  ( 67.5% of R2)
      Precipitation        LMG=0.0164  (  3.2% of R2)
      Temperature          LMG=0.0275  (  5.4% of R2)
      PET                  LMG=0.0411  (  8.1% of R2)
      Seasonal (sin)       LMG=0.0159  (  3.1% of R2)
      Seasonal (cos)       LMG=0.0639  ( 12.6% of R2)
    
    DA3 (Dry Andes S (DA3))  R2=0.265  n_basins=5  sig=***
      Glacier runoff       LMG=0.0248  (  9.4% of R2)
      Precipitation        LMG=0.0606  ( 22.9% of R2)
      Temperature          LMG=0.0365  ( 13.8% of R2)
      PET                  LMG=0.0245  (  9.2% of R2)
      Seasonal (sin)       LMG=0.0785  ( 29.7% of R2)
      Seasonal (cos)       LMG=0.0398  ( 15.0% of R2)
    
    WA1 (Wet Andes N (WA1))  R2=0.489  n_basins=6  sig=**
      Glacier runoff       LMG=0.0265  (  5.4% of R2)
      Precipitation        LMG=0.1661  ( 34.0% of R2)
      Temperature          LMG=0.0824  ( 16.9% of R2)
      PET                  LMG=0.0620  ( 12.7% of R2)
      Seasonal (sin)       LMG=0.1112  ( 22.8% of R2)
      Seasonal (cos)       LMG=0.0406  (  8.3% of R2)
    
    WA2 (Wet Andes C (WA2))  R2=0.430  n_basins=12  sig=***
      Glacier runoff       LMG=0.2991  ( 69.6% of R2)
      Precipitation        LMG=0.0415  (  9.6% of R2)
      Temperature          LMG=0.0357  (  8.3% of R2)
      PET                  LMG=0.0131  (  3.0% of R2)
      Seasonal (sin)       LMG=0.0328  (  7.6% of R2)
      Seasonal (cos)       LMG=0.0078  (  1.8% of R2)
    
    WA3: no results (too few obs)
    
    WA4 (S Patagonia (WA4))  R2=0.742  n_basins=4  sig=***
      Glacier runoff       LMG=0.4548  ( 61.3% of R2)
      Precipitation        LMG=0.0289  (  3.9% of R2)
      Temperature          LMG=0.0746  ( 10.0% of R2)
      PET                  LMG=0.0980  ( 13.2% of R2)
      Seasonal (sin)       LMG=0.0330  (  4.5% of R2)
      Seasonal (cos)       LMG=0.0528  (  7.1% of R2)
    
    WA5: no results (too few obs)
    
    WA6 (Tierra del Fuego (WA6))  R2=0.871  n_basins=3  sig=***
      Glacier runoff       LMG=0.6478  ( 74.4% of R2)
      Precipitation        LMG=0.0114  (  1.3% of R2)
      Temperature          LMG=0.0259  (  3.0% of R2)
      PET                  LMG=0.1059  ( 12.2% of R2)
      Seasonal (sin)       LMG=0.0168  (  1.9% of R2)
      Seasonal (cos)       LMG=0.0633  (  7.3% of R2)
    
    ======================================================================
    DATASET: ERA5
    ======================================================================
    
    OT3 (Altiplano (OT3))  R2=0.158  n_basins=2  sig=ns
      Glacier runoff       LMG=0.0046  (  2.9% of R2)
      Precipitation        LMG=0.0795  ( 50.4% of R2)
      Temperature          LMG=0.0247  ( 15.7% of R2)
      PET                  LMG=0.0201  ( 12.7% of R2)
      Seasonal (sin)       LMG=0.0120  (  7.6% of R2)
      Seasonal (cos)       LMG=0.0168  ( 10.6% of R2)
    
    DA1 (Dry Andes N (DA1))  R2=0.113  n_basins=6  sig=*
      Glacier runoff       LMG=0.0090  (  8.0% of R2)
      Precipitation        LMG=0.0009  (  0.8% of R2)
      Temperature          LMG=0.0740  ( 65.6% of R2)
      PET                  LMG=0.0158  ( 14.0% of R2)
      Seasonal (sin)       LMG=0.0045  (  4.0% of R2)
      Seasonal (cos)       LMG=0.0086  (  7.6% of R2)
    
    DA2 (Dry Andes C (DA2))  R2=0.398  n_basins=3  sig=***
      Glacier runoff       LMG=0.2142  ( 53.8% of R2)
      Precipitation        LMG=0.0188  (  4.7% of R2)
      Temperature          LMG=0.0302  (  7.6% of R2)
      PET                  LMG=0.0441  ( 11.1% of R2)
      Seasonal (sin)       LMG=0.0187  (  4.7% of R2)
      Seasonal (cos)       LMG=0.0721  ( 18.1% of R2)
    
    DA3 (Dry Andes S (DA3))  R2=0.224  n_basins=5  sig=***
      Glacier runoff       LMG=0.0147  (  6.6% of R2)
      Precipitation        LMG=0.0609  ( 27.2% of R2)
      Temperature          LMG=0.0331  ( 14.8% of R2)
      PET                  LMG=0.0198  (  8.9% of R2)
      Seasonal (sin)       LMG=0.0668  ( 29.9% of R2)
      Seasonal (cos)       LMG=0.0283  ( 12.7% of R2)
    
    WA1 (Wet Andes N (WA1))  R2=0.491  n_basins=6  sig=***
      Glacier runoff       LMG=0.0298  (  6.1% of R2)
      Precipitation        LMG=0.1650  ( 33.6% of R2)
      Temperature          LMG=0.0824  ( 16.8% of R2)
      PET                  LMG=0.0606  ( 12.3% of R2)
      Seasonal (sin)       LMG=0.1130  ( 23.0% of R2)
      Seasonal (cos)       LMG=0.0397  (  8.1% of R2)
    
    WA2 (Wet Andes C (WA2))  R2=0.320  n_basins=12  sig=***
      Glacier runoff       LMG=0.1838  ( 57.4% of R2)
      Precipitation        LMG=0.0464  ( 14.5% of R2)
      Temperature          LMG=0.0417  ( 13.0% of R2)
      PET                  LMG=0.0124  (  3.9% of R2)
      Seasonal (sin)       LMG=0.0292  (  9.1% of R2)
      Seasonal (cos)       LMG=0.0066  (  2.1% of R2)
    
    WA3: no results (too few obs)
    
    WA4 (S Patagonia (WA4))  R2=0.660  n_basins=4  sig=***
      Glacier runoff       LMG=0.3215  ( 48.7% of R2)
      Precipitation        LMG=0.0410  (  6.2% of R2)
      Temperature          LMG=0.0963  ( 14.6% of R2)
      PET                  LMG=0.1109  ( 16.8% of R2)
      Seasonal (sin)       LMG=0.0360  (  5.5% of R2)
      Seasonal (cos)       LMG=0.0543  (  8.2% of R2)
    
    WA5: no results (too few obs)
    
    WA6 (Tierra del Fuego (WA6))  R2=0.850  n_basins=3  sig=***
      Glacier runoff       LMG=0.6238  ( 73.4% of R2)
      Precipitation        LMG=0.0145  (  1.7% of R2)
      Temperature          LMG=0.0271  (  3.2% of R2)
      PET                  LMG=0.1045  ( 12.3% of R2)
      Seasonal (sin)       LMG=0.0171  (  2.0% of R2)
      Seasonal (cos)       LMG=0.0625  (  7.4% of R2)
    
    ======================================================================
    DATASET: CRU
    ======================================================================
    
    OT3 (Altiplano (OT3))  R2=0.196  n_basins=2  sig=***
      Glacier runoff       LMG=0.0519  ( 26.5% of R2)
      Precipitation        LMG=0.0714  ( 36.5% of R2)
      Temperature          LMG=0.0221  ( 11.3% of R2)
      PET                  LMG=0.0222  ( 11.3% of R2)
      Seasonal (sin)       LMG=0.0104  (  5.3% of R2)
      Seasonal (cos)       LMG=0.0178  (  9.1% of R2)
    
    DA1 (Dry Andes N (DA1))  R2=0.112  n_basins=6  sig=ns
      Glacier runoff       LMG=0.0104  (  9.3% of R2)
      Precipitation        LMG=0.0009  (  0.8% of R2)
      Temperature          LMG=0.0721  ( 64.6% of R2)
      PET                  LMG=0.0154  ( 13.8% of R2)
      Seasonal (sin)       LMG=0.0045  (  4.1% of R2)
      Seasonal (cos)       LMG=0.0082  (  7.4% of R2)
    
    DA2 (Dry Andes C (DA2))  R2=0.501  n_basins=3  sig=***
      Glacier runoff       LMG=0.3365  ( 67.2% of R2)
      Precipitation        LMG=0.0157  (  3.1% of R2)
      Temperature          LMG=0.0259  (  5.2% of R2)
      PET                  LMG=0.0414  (  8.3% of R2)
      Seasonal (sin)       LMG=0.0152  (  3.0% of R2)
      Seasonal (cos)       LMG=0.0659  ( 13.2% of R2)
    
    DA3 (Dry Andes S (DA3))  R2=0.265  n_basins=5  sig=***
      Glacier runoff       LMG=0.0264  ( 10.0% of R2)
      Precipitation        LMG=0.0595  ( 22.4% of R2)
      Temperature          LMG=0.0375  ( 14.1% of R2)
      PET                  LMG=0.0238  (  9.0% of R2)
      Seasonal (sin)       LMG=0.0780  ( 29.4% of R2)
      Seasonal (cos)       LMG=0.0400  ( 15.1% of R2)
    
    WA1 (Wet Andes N (WA1))  R2=0.497  n_basins=6  sig=***
      Glacier runoff       LMG=0.0212  (  4.3% of R2)
      Precipitation        LMG=0.1646  ( 33.1% of R2)
      Temperature          LMG=0.0853  ( 17.2% of R2)
      PET                  LMG=0.0646  ( 13.0% of R2)
      Seasonal (sin)       LMG=0.1176  ( 23.7% of R2)
      Seasonal (cos)       LMG=0.0436  (  8.8% of R2)
    
    WA2 (Wet Andes C (WA2))  R2=0.452  n_basins=12  sig=***
      Glacier runoff       LMG=0.3185  ( 70.5% of R2)
      Precipitation        LMG=0.0416  (  9.2% of R2)
      Temperature          LMG=0.0354  (  7.8% of R2)
      PET                  LMG=0.0133  (  2.9% of R2)
      Seasonal (sin)       LMG=0.0344  (  7.6% of R2)
      Seasonal (cos)       LMG=0.0084  (  1.9% of R2)
    
    WA3: no results (too few obs)
    
    WA4 (S Patagonia (WA4))  R2=0.741  n_basins=4  sig=***
      Glacier runoff       LMG=0.4368  ( 59.0% of R2)
      Precipitation        LMG=0.0276  (  3.7% of R2)
      Temperature          LMG=0.0701  (  9.5% of R2)
      PET                  LMG=0.1097  ( 14.8% of R2)
      Seasonal (sin)       LMG=0.0344  (  4.6% of R2)
      Seasonal (cos)       LMG=0.0621  (  8.4% of R2)
    
    WA5: no results (too few obs)
    
    WA6 (Tierra del Fuego (WA6))  R2=0.851  n_basins=3  sig=***
      Glacier runoff       LMG=0.6288  ( 73.9% of R2)
      Precipitation        LMG=0.0127  (  1.5% of R2)
      Temperature          LMG=0.0252  (  3.0% of R2)
      PET                  LMG=0.1044  ( 12.3% of R2)
      Seasonal (sin)       LMG=0.0169  (  2.0% of R2)
      Seasonal (cos)       LMG=0.0630  (  7.4% of R2)
    
    ======================================================================
    NATIONAL PANEL
    ======================================================================
    
    CR2MET  R2=0.380  n=6,715
      Glacier runoff       LMG=0.1791  ( 47.2% of R2)
      Precipitation        LMG=0.1561  ( 41.1% of R2)
      Temperature          LMG=0.0058  (  1.5% of R2)
      PET                  LMG=0.0080  (  2.1% of R2)
      Seasonal (sin)       LMG=0.0212  (  5.6% of R2)
      Seasonal (cos)       LMG=0.0096  (  2.5% of R2)
    
    ERA5  R2=0.335  n=6,715
      Glacier runoff       LMG=0.1361  ( 40.6% of R2)
      Precipitation        LMG=0.1593  ( 47.5% of R2)
      Temperature          LMG=0.0053  (  1.6% of R2)
      PET                  LMG=0.0072  (  2.2% of R2)
      Seasonal (sin)       LMG=0.0196  (  5.9% of R2)
      Seasonal (cos)       LMG=0.0075  (  2.2% of R2)
    
    CRU  R2=0.374  n=6,715
      Glacier runoff       LMG=0.1701  ( 45.5% of R2)
      Precipitation        LMG=0.1589  ( 42.5% of R2)
      Temperature          LMG=0.0056  (  1.5% of R2)
      PET                  LMG=0.0090  (  2.4% of R2)
      Seasonal (sin)       LMG=0.0203  (  5.4% of R2)
      Seasonal (cos)       LMG=0.0100  (  2.7% of R2)


### Optional: seasonality specification sensitivity check

`sin_month`/`cos_month` models the seasonal cycle as one smooth symmetric
wave -- a modeling *choice*, not a fact about the hydrology. This check
asks: does glacier runoff's share of R2 (its LMG%) change much if
seasonality is instead modeled with 11 monthly dummy variables (no shape
assumption at all)?

- If LMG% barely moves between the two specifications, that's reassuring
  -- the "glacier runoff explains X% of variance" finding isn't an
  artifact of how seasonality was modeled.
- If it moves a lot, that's a real caveat to disclose -- part of what
  looks like "glacier signal" could actually be seasonality the sin/cos
  pair failed to capture, leaking into the glacier coefficient instead.

In the original run (all_glacierized basin set) this shifted LMG% by only
a few points per cluster (e.g. WA2: 85.8% vs 84.9%; DA1: 5.9% vs 3.7%) --
reassuring, not a concern. Off by default since it's expensive (Monte
Carlo LMG over 15 predictors). Set the flag below to `True` and rerun this
cell to check it again for the currently-active `BASIN_SET`.

    Seasonality sensitivity check skipped (RUN_SEASONALITY_SENSITIVITY = False)


## 6. Per-basin regression + significance

Uses bootstrap confidence intervals (rather than a plain p-value cutoff)
to flag which basins show a significant glacier signal -- the CI excluding
zero is the significance criterion used throughout the rest of this
notebook.

    Per-basin regressions with bootstrap CI (all datasets)...


    CR2MET: 16/41 significant (39%)  median R2=0.573


    ERA5: 13/41 significant (32%)  median R2=0.572


    CRU: 9/41 significant (22%)  median R2=0.573
    
    Robust across all 3 datasets: 2 basins
    gauge_id                       gauge_name cluster        lat       r2  glacier_area_km2
    12291001        Rio Prat En Desembocadura     WA4 -51.473000 0.317833             0.063
    11711000 Rio Pascua Ante Junta Rio Quetru     WA4 -48.442483 0.885682          2378.184


    Per-basin significance and R2 by cluster -- Final basin set (n=41)
    Cluster n_basins  CR2MET sig%  ERA5 sig%  CRU sig%  CR2MET R2  ERA5 R2  CRU R2
    -------------------------------------------------------------------------------------
    OT3            2 50%          0%         50%       0.295      0.273    0.279
    DA1            6 33%          17%        17%       0.056      0.060    0.055
    DA2            3 33%          0%         0%        0.453      0.442    0.443
    DA3            5 40%          0%         20%       0.550      0.551    0.562
    WA1            6 17%          33%        50%       0.733      0.729    0.734
    WA2           12 17%          25%        8%        0.610      0.629    0.608
    WA4            4 100%         100%       50%       0.591      0.579    0.571
    WA6            3 100%         100%       0%        0.578      0.581    0.557


## 7. What controls per-basin significance?

Compares significant vs. non-significant basins across basin/glacier
characteristics (elevation, snow fraction, baseflow index, ice volume,
climate). Includes a WA1-specific deep dive (the "paradox" cluster, where
the *least* glacierized basins showed the strongest signal -- driven by
absence of competing snowmelt, not glacier size) and an all-Chile
version that reveals three distinct regional mechanisms.

    Glacier statistics loaded: 13161 glaciers across 10 clusters


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/regression/final_basin_set/basin_characteristics.csv
    Total basins: 41  |  Significant (CR2MET): 16  |  Robust (all 3): 2


    WA1: significant vs non-significant basins (CR2MET, n_sig=1, n_ns=5)
    Characteristic                         Sig             Not sig         Diff
    --------------------------------------------------------------------------------
    Basin area (km2)                              6495.171       10405.209 -38%
    Glacier area (km2)                              46.042          50.824 -9%
    Glacier % of basin                               0.709           0.306 +132%
    Total ice volume (km3)                           3.677           2.103 +75%
    Glacier-to-gauge distance (km)                  91.379         126.800 -28%
    Gauge outlet elevation (m)                       9.000          10.000 -10%
    Mean basin elevation (m)                       693.880         701.522 -1%
    Baseflow index                                     nan           0.685 n/a
    Fraction precip as snow                          0.004           0.001 +320%
    Mean annual precip (mm/yr)                    2511.039        1704.535 +47%
    Mean summer precip DJF (mm)                    268.975         123.933 +117%
    Mean annual temp (C)                             3.976           4.344 -8%
    Mean summer temp DJF (C)                         7.123           8.415 -15%
    Mean winter temp JJA (C)                         0.898           0.959 -6%
    Mean annual Q (km3/yr)                          14.154          16.135 -12%
    Mean summer Q DJF (km3/yr)                       1.862           1.766 +5%
    Mean winter Q JJA (km3/yr)                       6.110           7.342 -17%


    ALL BASINS: significant vs non-significant (CR2MET) -- Final basin set (n=41)
    
    Characteristic                         Sig (n=16)      Not sig (n=25)  Diff
    --------------------------------------------------------------------------------
    Basin area (km2)                              1010.454        4839.047 -79%
    Glacier area (km2)                               2.888          32.393 -91%
    Glacier % of basin                               0.221           0.519 -58%
    Total ice volume (km3)                           0.067           1.287 -95%
    Glacier-to-gauge distance (km)                  35.097          51.823 -32%
    Gauge outlet elevation (m)                      14.000          50.000 -72%
    Mean basin elevation (m)                       936.990        1027.344 -9%
    Baseflow index                                   0.757           0.791 -4%
    Fraction precip as snow                          0.100           0.082 +21%
    Mean annual precip (mm/yr)                     924.977        1461.183 -37%
    Mean summer precip DJF (mm)                    214.846         132.594 +62%
    Mean annual temp (C)                             0.793           1.658 -52%
    Mean summer temp DJF (C)                         4.259           6.730 -37%
    Mean winter temp JJA (C)                        -3.216          -2.577 -25%
    Mean annual Q (km3/yr)                           0.449           2.653 -83%
    Mean summer Q DJF (km3/yr)                       0.068           0.609 -89%
    Mean winter Q JJA (km3/yr)                       0.113           0.494 -77%
    
    
    BY CLUSTER:
    
    DA1 (2/6 significant):
      glacier_area_km2                    1.750      2.347 -25%
      glac_pct                            0.052      0.046 +12%
      ice_vol_km3                         0.032      0.032 +1%
      frac_snow                           0.373      0.245 +52%
      outlet_elev_m                    2494.000    525.000 +375%
      baseflow_index                      0.903      0.858 +5%
      tmean_winter                       -5.521     -1.619 -241%
      q_summer_km3                        0.006      0.033 -81%
    
    DA3 (2/5 significant):
      glacier_area_km2                    2.165     37.541 -94%
      glac_pct                            0.095      4.971 -98%
      ice_vol_km3                         0.064      1.683 -96%
      frac_snow                           0.075      0.693 -89%
      outlet_elev_m                     353.000   1104.000 -68%
      baseflow_index                      0.729      0.756 -4%
      tmean_winter                       -0.241     -4.165 +94%
      q_summer_km3                        0.278      0.609 -54%
    
    WA1 (1/6 significant):
      glacier_area_km2                   46.042     50.824 -9%
      glac_pct                            0.709      0.306 +132%
      ice_vol_km3                         3.677      2.103 +75%
      frac_snow                           0.004      0.001 +320%
      outlet_elev_m                       9.000     10.000 -10%
      tmean_winter                        0.898      0.959 -6%
      q_summer_km3                        1.862      1.766 +5%
    
    WA2 (2/12 significant):
      glacier_area_km2                    4.631     10.265 -55%
      glac_pct                            0.221      0.790 -72%
      ice_vol_km3                         0.299      0.334 -10%
      frac_snow                           0.111      0.075 +48%
      outlet_elev_m                     247.500     15.500 +1497%
      tmean_winter                       -2.110     -2.781 +24%
      q_summer_km3                        1.009      0.878 +15%
    
    WA4 (4/4 significant):



    
![png](04_regression_analysis_files/04_regression_analysis_24_1.png)
    


**Interpretive summary from the source analysis (all_glacierized basin
set), kept as documented findings -- re-verify against whichever basin set
is currently active before citing:**

- **National pattern:** significant basins tend to be smaller, drier,
  lower-elevation systems where glacier signal is large relative to total
  flow -- not the large wet Patagonian systems where precipitation
  dominates.
- **Dry Andes (DA1):** significance driven by glacier *size* -- bigger
  glaciers produce more melt, detectable above near-zero precipitation
  noise.
- **Wet Andes transition zone (WA1, DA3):** significance driven by
  *thermal regime* -- warmer, lower-elevation, low-snow basins have no
  competing snowmelt signal. The most glacierized WA1 volcanic basins
  (Allipen, Trancura, Cautin, Lonquimay) paradoxically show the *weakest*
  signal, masked by snowmelt and volcanic-aquifer baseflow.
- **Patagonia (WA3, WA4):** significance driven by *glacierization
  relative to total flow* -- the largest, most glacierized systems (Baker,
  Pascua) are non-significant because precipitation dominates total Q;
  smaller basins with a large glacier fraction of a small total flow show
  the clearest signal.
- Statistical significance and physical magnitude are different things:
  a small glacier can be a *statistically detectable* driver of monthly
  variability without being a *physically dominant* water source. Keep
  this distinction explicit in the paper -- detecting signal is not the
  same as claiming basins are glacier-dependent for water management.


    Basins with glacier area < 5 km2 but n_sig >= 2 (7 found):
    12291001   Rio Prat En Desembocadura           glac=0.06 km2  basin=220 km2  mean_ann_frac(CR2MET)=0.13%  n_sig=3  cluster=WA4
    12452001   Rio Perez En Desembocadura          glac=0.24 km2  basin=308 km2  mean_ann_frac(CR2MET)=0.12%  n_sig=2  cluster=WA4
    6013001    Rio Claro En Hacienda Las Nieves    glac=0.29 km2  basin=245 km2  mean_ann_frac(CR2MET)=0.35%  n_sig=2  cluster=DA3
    11143002   Rio Moro Antes Junta Rio Cisnes     glac=0.30 km2  basin=134 km2  mean_ann_frac(CR2MET)=0.48%  n_sig=2  cluster=WA2
    12582001   Rio San Juan En Desembocadura       glac=0.58 km2  basin=864 km2  mean_ann_frac(CR2MET)=0.11%  n_sig=2  cluster=WA6
    12448001   Rio Grande En Isla Riesco           glac=2.60 km2  basin=604 km2  mean_ann_frac(CR2MET)=0.80%  n_sig=2  cluster=WA6
    3404001    Rio Jorquera En Vertedero           glac=3.18 km2  basin=4198 km2  mean_ann_frac(CR2MET)=9.34%  n_sig=2  cluster=DA1
    
    These are cases where the glacier contribution is a tiny physical fraction
    of streamflow (often <1%) but is still a statistically consistent enough
    seasonal signal to register as significant. Not a modeling artifact --
    statistical detectability and physical importance are simply different
    questions. Frame accordingly in the paper.


## 8. Noah's question -- gauged basins with <=100 km2 glacier area

    Gauged basins with <=100 km2 glacier area: 33 (of 41 total, final_basin_set)
    Latitude range: -53.6S to -18.1S
    Clusters represented: ['DA1', 'DA2', 'DA3', 'OT3', 'WA1', 'WA2', 'WA4', 'WA6']



    
![png](04_regression_analysis_files/04_regression_analysis_28_1.png)
    


## 9. Routing lag (not applied)

No lag is applied anywhere in the analysis (decision 2026-11-19). The old detector picked the strongest |r| up to 6 months, which let negative correlations and seasonal artifacts through as "lags". Fractions use the same month for glacier runoff and Q; notebook 05 tests routing through basin storage separately. The two lag cells that were here, and their output `glacier_fractions_lag_corrected.csv`, were removed.

## 10. Figures: R2 across spatial scales, significance maps


    
![png](04_regression_analysis_files/04_regression_analysis_31_0.png)
    



    
![png](04_regression_analysis_files/04_regression_analysis_32_0.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/regression/final_basin_set/significance_map.png
    
    Robust (all 3 datasets): 2 of 41 basins
    Significant in at least 1: 25



    
![png](04_regression_analysis_files/04_regression_analysis_33_0.png)
    


## Summary

- **National level:** glacier runoff is a statistically significant
  predictor of monthly streamflow pooled across all basins (R2 varies by
  dataset -- see Section 4 output for the currently-active basin set).
- **Cluster level:** R2 and glacier LMG share vary substantially by
  region -- see Section 5.
- **Basin level:** only a minority of basins show a signal robust across
  all three climate datasets; detectability is driven by hydrological
  context (thermal regime, snow competition, relative glacierization), not
  simply glacier size -- see Section 7's three-mechanism regional synthesis.
- **Lag:** WA1's apparent 5.5-month lag was a seasonal-aliasing artifact;
  genuine routing delays (~1 month) exist in DA2, WA2, WA3, WA4.
- **Noah's question:** see Section 8 for the count/latitude range of small
  glacierized (<=100 km2) gauged basins in the currently-active basin set.

**To compare across basin definitions:** change `BASIN_SET` in Section 1
and rerun top to bottom. Each run's outputs land in a separate
`Output/regression/<BASIN_SET>/` subfolder so results from different runs
don't overwrite each other.

