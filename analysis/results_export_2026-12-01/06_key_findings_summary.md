# 06. Key Findings Summary: Glacier Evolution, Streamflow Contribution, and Drought

Merged from `07_key_findings` and `agu_runthrough`. Runs on one basin set: the final basins from `02_final_basin_set.ipynb`, with results from `03_glacier_streamflow_fraction.ipynb` (run both first).

Key questions:
1. How are glaciers evolving 2000-2019 (MB timeseries for all glaciers, by region)?
2. Using MB timeseries and historic streamflow data, how much are glaciers contributing to streamflow (full timeseries, peak ablation, pre- vs. post-2010 megadrought impact)?
3. How is the relative importance of glaciers changing through time and with drought?

**What was merged and what was dropped**
- Kept from the old 07: everything in Sections 0 to 3, the Chow test, the peak-water check, the regression (3d) and the export for Alexis.
- Taken from the AGU notebook: the peak absolute melt month cell and the two extra Section 2 maps (3-panel and megadrought).
- Fractions for pre- vs post-2010 periods and the Q-decline vs melt-change split (Sections 2c and 3c) use the mean of yearly ratios, matching Sections 2a and 3a. The AGU notebook used the ratio of pooled sums, which understates drought-year spikes and overstates the Q-decline share.
- Removed because they only existed to compare basin sets or chase problems in the old sets: loading three basin sets, duplicate-basin detection, grouped/leaf/major maps, and the checks on the 9 flagged basins and the WA1 ERA5 February anomaly. Open checks that still apply are in the last section.

**All written findings (the text cells and the SUMMARY) come from the old 143-basin run. Do not cite them until they are rewritten from the new output.**

## Cell 0: Setup, paths, data loading

    BASIN_SET = "final_basin_set"  |  loading from /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins
      RESULTS loaded: 41 gauges
      Dropped by the high-fraction check: 0
      GAUGE_INFO_FRAC: 41 basins
    Cell 0 complete


## Start with model validation and dataset comparison

    OT3: 34 glaciers with GMB
    DA1: 422 glaciers with GMB
    DA2: 200 glaciers with GMB
    DA3: 410 glaciers with GMB
    WA1: 678 glaciers with GMB
    WA2: 2924 glaciers with GMB
    WA3: 436 glaciers with GMB
    WA4: 4713 glaciers with GMB
    WA5: 702 glaciers with GMB
    WA6: 2642 glaciers with GMB


    N glaciers and total area (km2) per dataset per cluster:
    Cluster     CR2MET   (km2)      ERA5   (km2)       CRU   (km2)GMB [m w.e./yr]   (km2)
    --------------------------------------------------------------------------------
    OT3             34   13.2         34   13.2         34   13.2         34   13.2 
    DA1            422  148.1        421  148.1        421  148.1        422  148.1 
    DA2            200  253.9        200  253.9        200  253.9        200  253.9 
    DA3            410  390.6        410  390.6        410  390.6        410  390.6 
    WA1            670  304.5        670  304.5        671  307.8        678  307.9 
    WA2           2915 1736.3       2914 1735.9       2912 1734.2       2924 1737.9 
    WA3            436 7416.8        436 7416.8        434 7416.7        436 7416.8 
    WA4           4678 5354.9       4688 5356.3       4665 5351.7       4713 5360.1 
    WA5            698 1151.3        700 1151.4        695 1148.4        702 1151.4 
    WA6           2575 3604.5       2597 3614.1       2572 3625.2       2642 3662.2 
    
    Section 0 complete -- proceed to Section 1 (Q1: MB evolution)



    
![png](06_key_findings_summary_files/06_key_findings_summary_6_0.png)
    


    Section 0.3: National glacier water fluxes by dataset
    UNITS: km3 water-equiv per year (averaged 2000-2019, n=20 yrs)
    ===========================================================================
    Dataset        Melt   Snowfall   Liq.prcp
    ---------------------------------------------------------------------------
    CR2MET         48.2       31.7       32.6
    ERA5           72.7       55.7       29.8
    CRU            27.4       11.1       20.6



    
![png](06_key_findings_summary_files/06_key_findings_summary_7_1.png)
    


    
    ===========================================================================
    INTERPRETATION: Why do the three datasets disagree?
    ===========================================================================
    Melt disagreement (max-min):     45.3 km3/yr
    Snowfall disagreement (max-min): 44.6 km3/yr
    These two numbers differ by 1.6%.
    
    Melt disagreement approx. equals snowfall disagreement. This is expected from the
    calibration: every dataset must match the same geodetic MB, so extra snowfall has
    to be balanced by extra melt. The datasets therefore differ mainly in how much snow
    ACCUMULATES on the glaciers. Accumulation depends on both precipitation amount and
    temperature (colder forcing puts more precipitation into snow), so this test alone
    does not show whether precipitation or temperature differences dominate.


# SECTION 1 -- Q1: How are glaciers evolving from 2000-2019?


    
![png](06_key_findings_summary_files/06_key_findings_summary_9_0.png)
    


    Section 1.2: MB trend significance -- full record vs. post-2010-only
    Cluster Dataset  Full trend p  sig   Post-2010 trend p  sig
    ----------------------------------------------------------------------------------------------------
    OT3    CR2MET          0.5549 ns                0.3350 ns
    OT3    ERA5            0.0054 **                0.1240 ns
    OT3    CRU             0.0942 ns                0.2820 ns
    DA1    CR2MET          0.0012 **                0.4777 ns
    DA1    ERA5            0.0951 ns                0.6298 ns
    DA1    CRU             0.3846 ns                0.5339 ns
    DA2    CR2MET          0.0000 ***               0.1450 ns
    DA2    ERA5            0.2733 ns                0.7858 ns
    DA2    CRU             0.0010 ***               0.2974 ns
    DA3    CR2MET          0.0001 ***               0.2050 ns
    DA3    ERA5            0.2624 ns                0.8664 ns
    DA3    CRU             0.0006 ***               0.1646 ns
    WA1    CR2MET          0.0018 **                0.7142 ns
    WA1    ERA5            0.0024 **                0.7052 ns
    WA1    CRU             0.0002 ***               0.1821 ns
    WA2    CR2MET          0.1571 ns                0.5803 ns
    WA2    ERA5            0.0843 ns                0.9887 ns
    WA2    CRU             0.0006 ***               0.1869 ns
    WA3    CR2MET          0.1689 ns                0.1306 ns
    WA3    ERA5            0.0355 *                 0.2800 ns
    WA3    CRU             0.0051 **                0.3862 ns
    WA4    CR2MET          0.4290 ns                0.2742 ns
    WA4    ERA5            0.1140 ns                0.3465 ns
    WA4    CRU             0.0086 **                0.5040 ns
    WA5    CR2MET          0.2166 ns                0.1679 ns
    WA5    ERA5            0.0608 ns                0.2158 ns
    WA5    CRU             0.0376 *                 0.6441 ns
    WA6    CR2MET          0.4528 ns                0.1061 ns
    WA6    ERA5            0.1852 ns                0.0644 ns
    WA6    CRU             0.0149 *                 0.5331 ns
    
    Section 1.2b: Period comparison (t-test), 2000-2009 vs 2010-2019 means
    Cluster Dataset  2000-09   2010-19   Change   period_p  sig
    --------------------------------------------------------------------------------
    OT3    CR2MET      -0.057    -0.266   -0.209    0.4095 ns
    OT3    ERA5         0.020    -0.343   -0.363    0.0421 *
    OT3    CRU         -0.085    -0.238   -0.154    0.2864 ns
    DA1    CR2MET       0.022    -0.220   -0.242    0.0084 **
    DA1    ERA5         0.049    -0.246   -0.295    0.0695 ns
    DA1    CRU         -0.023    -0.175   -0.152    0.3833 ns
    DA2    CR2MET       0.003    -0.583   -0.586    0.0001 ***
    DA2    ERA5        -0.120    -0.460   -0.340    0.1512 ns
    DA2    CRU         -0.063    -0.517   -0.454    0.0020 **
    DA3    CR2MET      -0.188    -0.924   -0.736    0.0008 ***
    DA3    ERA5        -0.448    -0.664   -0.217    0.3993 ns
    DA3    CRU         -0.379    -0.733   -0.353    0.0033 **
    WA1    CR2MET      -0.059    -0.748   -0.689    0.0050 **
    WA1    ERA5        -0.119    -0.689   -0.570    0.0068 **
    WA1    CRU         -0.201    -0.608   -0.407    0.0004 ***
    WA2    CR2MET      -0.559    -0.724   -0.165    0.4235 ns
    WA2    ERA5        -0.363    -0.921   -0.558    0.0872 ns
    WA2    CRU         -0.530    -0.758   -0.228    0.0079 **
    WA3    CR2MET      -1.205    -1.358   -0.153    0.3763 ns
    WA3    ERA5        -0.919    -1.644   -0.725    0.1504 ns
    WA3    CRU         -1.191    -1.372   -0.181    0.0256 *
    WA4    CR2MET      -0.547    -0.566   -0.019    0.9191 ns
    WA4    ERA5        -0.383    -0.729   -0.347    0.3572 ns
    WA4    CRU         -0.479    -0.636   -0.156    0.0490 *
    WA5    CR2MET      -0.503    -0.642   -0.140    0.4503 ns
    WA5    ERA5        -0.277    -0.867   -0.590    0.2422 ns
    WA5    CRU         -0.478    -0.683   -0.205    0.0526 ns
    WA6    CR2MET      -0.581    -0.590   -0.009    0.9664 ns
    WA6    ERA5        -0.490    -0.666   -0.177    0.5736 ns
    WA6    CRU         -0.481    -0.683   -0.202    0.0352 *


    MB series variability by cluster and dataset (SD of annual MB, m w.e./yr)
    ==========================================================================================
    Cluster CR2MET SD  ERA5 SD    CRU SD      CR2MET slope  ERA5 slope  CRU slope 
    ------------------------------------------------------------------------------------------
    OT3         0.548      0.406      0.315        -0.0130     -0.0411    -0.0204
    DA1         0.217      0.365      0.378        -0.0247     -0.0237    -0.0131
    DA2         0.393      0.523      0.359        -0.0526     -0.0227    -0.0412
    DA3         0.549      0.557      0.290        -0.0694     -0.0248    -0.0345
    WA1         0.587      0.501      0.291        -0.0648     -0.0541    -0.0361
    WA2         0.446      0.730      0.203        -0.0248     -0.0488    -0.0241
    WA3         0.376      1.115      0.186        -0.0204     -0.0890    -0.0189
    WA4         0.391      0.818      0.180        -0.0124     -0.0504    -0.0174
    WA5         0.400      1.104      0.240        -0.0195     -0.0796    -0.0190
    WA6         0.441      0.677      0.219        -0.0133     -0.0354    -0.0198
    
    INTERPRETATION GUIDE:
    If ERA5_sd > CR2MET_sd and ERA5_sd > CRU_sd, AND ERA5_slope is similar in
      sign/magnitude to the other two -> ERA5 is noisier but not wrong (a power issue).
    If ERA5_slope is smaller in magnitude or flips sign vs. the other two
      -> ERA5 genuinely disagrees about the underlying climate signal.
    
    ERA5 is the noisiest of the 3 in 7/10 clusters.


    Section 1.2d: Chow test for structural break at 2010
    (Tests whether pre/post-2010 regimes differ significantly from a single continuous trend)
    ==========================================================================================
    Cluster Dataset  Chow F     Chow p     sig   Interpretation
    ------------------------------------------------------------------------------------------
    OT3    CR2MET        1.606     0.2313 ns    no significant break (single trend adequate)
    OT3    ERA5          0.249     0.7825 ns    no significant break (single trend adequate)
    OT3    CRU           0.443     0.6500 ns    no significant break (single trend adequate)
    DA1    CR2MET        0.620     0.5506 ns    no significant break (single trend adequate)
    DA1    ERA5          0.433     0.6558 ns    no significant break (single trend adequate)
    DA1    CRU           0.915     0.4206 ns    no significant break (single trend adequate)
    DA2    CR2MET        0.632     0.5441 ns    no significant break (single trend adequate)
    DA2    ERA5          0.699     0.5116 ns    no significant break (single trend adequate)
    DA2    CRU           0.259     0.7749 ns    no significant break (single trend adequate)
    DA3    CR2MET        0.256     0.7775 ns    no significant break (single trend adequate)
    DA3    ERA5          0.160     0.8537 ns    no significant break (single trend adequate)
    DA3    CRU           0.204     0.8177 ns    no significant break (single trend adequate)
    WA1    CR2MET        0.491     0.6206 ns    no significant break (single trend adequate)
    WA1    ERA5          0.387     0.6854 ns    no significant break (single trend adequate)
    WA1    CRU           0.587     0.5676 ns    no significant break (single trend adequate)
    WA2    CR2MET        0.489     0.6222 ns    no significant break (single trend adequate)
    WA2    ERA5          0.205     0.8165 ns    no significant break (single trend adequate)
    WA2    CRU           0.102     0.9038 ns    no significant break (single trend adequate)
    WA3    CR2MET        0.619     0.5511 ns    no significant break (single trend adequate)
    WA3    ERA5          0.283     0.7572 ns    no significant break (single trend adequate)
    WA3    CRU           0.487     0.6233 ns    no significant break (single trend adequate)
    WA4    CR2MET        0.703     0.5098 ns    no significant break (single trend adequate)
    WA4    ERA5          0.411     0.6697 ns    no significant break (single trend adequate)
    WA4    CRU           0.625     0.5477 ns    no significant break (single trend adequate)
    WA5    CR2MET        0.555     0.5847 ns    no significant break (single trend adequate)
    WA5    ERA5          0.378     0.6913 ns    no significant break (single trend adequate)
    WA5    CRU           0.181     0.8359 ns    no significant break (single trend adequate)
    WA6    CR2MET        1.150     0.3415 ns    no significant break (single trend adequate)
    WA6    ERA5          1.120     0.3505 ns    no significant break (single trend adequate)
    WA6    CRU           0.122     0.8857 ns    no significant break (single trend adequate)
    
    0/30 cluster-dataset combinations show a significant structural break at 2010.


## no breakpoint, this is a monotonic trend 


    
![png](06_key_findings_summary_files/06_key_findings_summary_13_0.png)
    


    Section 1.4: Volume change summary by cluster and dataset
    Cluster Dataset  Vol 2000  Vol 2019  % chg    Trend km3/yr  p        sig
    -----------------------------------------------------------------------------------------------
    OT3    CR2MET        0.21      0.17   -16.5%       -0.0029   0.0000 ***
    OT3    ERA5          0.23      0.18   -18.9%       -0.0024   0.0000 ***
    OT3    CRU           0.34      0.30   -11.8%       -0.0020   0.0000 ***
    DA1    CR2MET        5.63      5.41    -3.9%       -0.0162   0.0000 ***
    DA1    ERA5          5.67      5.48    -3.4%       -0.0107   0.0003 ***
    DA1    CRU           5.67      5.47    -3.6%       -0.0180   0.0000 ***
    DA2    CR2MET       17.44     16.28    -6.6%       -0.0626   0.0000 ***
    DA2    ERA5         17.41     16.33    -6.2%       -0.0566   0.0000 ***
    DA2    CRU          17.34     16.23    -6.4%       -0.0602   0.0000 ***
    DA3    CR2MET       28.03     25.13   -10.3%       -0.1857   0.0000 ***
    DA3    ERA5         28.17     25.19   -10.6%       -0.1977   0.0000 ***
    DA3    CRU          27.80     24.82   -10.7%       -0.1846   0.0000 ***
    WA1    CR2MET       16.28     13.99   -14.1%       -0.1341   0.0000 ***
    WA1    ERA5         16.18     13.84   -14.5%       -0.1336   0.0000 ***
    WA1    CRU          16.46     14.06   -14.6%       -0.1237   0.0000 ***
    WA2    CR2MET       94.82     73.61   -22.4%       -1.1840   0.0000 ***
    WA2    ERA5         93.98     72.61   -22.7%       -1.1909   0.0000 ***
    WA2    CRU          95.08     73.23   -23.0%       -1.1608   0.0000 ***
    WA3    CR2MET     2241.17   2040.14    -9.0%      -10.4180   0.0000 ***
    WA3    ERA5       2238.88   2022.54    -9.7%      -12.0183   0.0000 ***
    WA3    CRU        2241.06   2044.25    -8.8%      -10.4718   0.0000 ***
    WA4    CR2MET      475.48    414.61   -12.8%       -3.2426   0.0000 ***
    WA4    ERA5        474.76    413.70   -12.9%       -3.4443   0.0000 ***
    WA4    CRU         475.84    415.55   -12.7%       -3.2568   0.0000 ***
    WA5    CR2MET      181.29    167.08    -7.8%       -0.7273   0.0000 ***
    WA5    ERA5        180.82    164.63    -9.0%       -0.8970   0.0000 ***
    WA5    CRU         181.22    167.12    -7.8%       -0.7565   0.0000 ***
    WA6    CR2MET      345.91    304.76   -11.9%       -2.1161   0.0000 ***
    WA6    ERA5        345.90    308.86   -10.7%       -1.8613   0.0000 ***
    WA6    CRU         349.97    308.09   -12.0%       -2.2528   0.0000 ***


Glacier volume declined significantly in every cluster and every climate
dataset over 2000-2019, with relative losses ranging from ~1.4-1.9% in
WA5 to 22.4-23.0% in WA2. Unlike annual mass balance (sensitive to
climate-forcing choice in several clusters), cumulative volume loss
showed strong agreement across CR2MET, ERA5, and CRU in both magnitude
and direction -- the relative rate of glacier volume decline is robust,
largely independent of climate dataset choice.

    Section 1.4: MB change decomposition, 2010-2019 vs 2000-2009 (worsening-MB basins, medians)
    Shares only where |MB change| >= 10% of baseline MB (n_share); snow/melt changes use all basins (n)
    Cluster Dataset  n   Snow d%   Melt d%   n_share  % accum   % ablat
    --------------------------------------------------------------------------------
    OT3    CR2MET     2     -8.1%    +12.0%        2     54.4%     45.6%
    OT3    ERA5       2     -4.8%    +33.0%        2     19.2%     80.8%
    OT3    CRU        2     -8.7%    +59.0%        2     13.7%     86.3%
    DA1    CR2MET     6    -16.3%    +18.0%        6     56.2%     43.8%
    DA1    ERA5       6    -16.9%    +41.6%        6     33.2%     66.8%
    DA1    CRU        6     -5.7%    +44.0%        6     10.2%     89.8%
    DA2    CR2MET     3    -44.6%    +20.9%        3     67.5%     32.5%
    DA2    ERA5       3    -27.9%     -0.5%        3    102.2%     -2.2%
    DA2    CRU        3    -40.5%    +26.7%        3     59.2%     40.8%
    DA3    CR2MET     5    -42.4%     +2.6%        5     94.1%      5.9%
    DA3    ERA5       5    -30.7%    -17.1%        5    200.0%   -200.0%
    DA3    CRU        5    -44.7%     -4.3%        5    115.5%    -15.5%
    WA1    CR2MET     6    -24.4%     +4.0%        6     83.5%     16.5%
    WA1    ERA5       6    -20.7%     +5.7%        6     77.5%     22.5%
    WA1    CRU        6    -27.8%     +4.3%        6     84.4%     15.6%
    WA2    CR2MET    11    -10.8%     +3.8%        9     76.2%     23.8%
    WA2    ERA5      12    -10.7%    +11.8%       12     47.1%     52.9%
    WA2    CRU       12    -16.0%     +7.9%       12     68.9%     31.1%
    WA4    CR2MET     3     +4.7%     +4.3%        2     54.3%     45.7%
    WA4    ERA5       3     -3.1%    +12.1%        3     18.8%     81.2%
    WA4    CRU        4    -17.2%     +0.7%        4    116.0%    -16.0%
    WA6    CR2MET     2     -0.7%     +5.6%        2     16.6%     83.4%
    WA6    ERA5       2     +2.7%    +10.0%        2    -51.2%    151.2%
    WA6    CRU        2    -16.1%     +6.5%        2     64.3%     35.7%
    
    Section 1 complete -- proceed to Section 1.5 (lag detection)


### Interpreting the accumulation/ablation decomposition -- what "less snow" actually means physically

Across most of Chile's glacierized regions (DA2, DA3, WA1, WA2, and
parts of WA3/WA4/WA6), the median decomposition above shows mass-balance
decline is primarily **accumulation-driven** (falling snowfall), with
melt change often small. This should NOT be read as "melt doesn't
matter" -- the correct physical framing is:

**A glacier's ice only shrinks when melt exceeds new snow input in a
given year.** If melt stays roughly the same from year to year but
snowfall declines, the *same amount of melt* now has less fresh snow to
consume before it starts eating into the glacier's underlying ice
reserve. In other words: declining accumulation doesn't mean the
glacier is "safe" from melt -- it means the snow buffer that used to
absorb that melt is thinner, so the same melt energy converts directly
to ice loss instead. The glacier shrinks either way; a declining-snow
regime and an increasing-melt regime just get there through different
mechanisms.

**DA1 is the clear exception and the more acute case**: there, MB
decline is 84-99% *ablation*-driven -- melt itself is increasing, not
just snow declining. That's a genuine warming/melt-rate signal on top of
the ice-reserve mechanism described above, and it's consistent with
DA1 also showing the most dramatic streamflow-contribution changes in
Section 2 below (pending the >100% peak-month fix -- see Cell 0b).

    Section 1.5: Deseasonalized lag detection by cluster and dataset (positive r only, max lag 2)
    ================================================================================
    
    --- CR2MET ---
    Cluster n    Raw median  Deseas median Detected lag
    ----------------------------------------------------------------------
    OT3       2         0.5           1.0 1 month(s)
    DA1       6         0.0           0.0 0 month(s)
    DA2       3         0.0           0.0 0 month(s)
    DA3       5         0.0           0.0 0 month(s)
    WA1       6         2.0           0.0 0 month(s)
    WA2      12         1.0           0.0 0 month(s)
    WA4       4         0.0           1.5 2 month(s)
    WA6       3         2.0           2.0 2 month(s)
    
    --- ERA5 ---
    Cluster n    Raw median  Deseas median Detected lag
    ----------------------------------------------------------------------
    OT3       2         1.5           0.0 0 month(s)
    DA1       6         0.0           0.0 0 month(s)
    DA2       3         0.0           0.0 0 month(s)
    DA3       5         0.0           0.0 0 month(s)
    WA1       6         2.0           1.0 1 month(s)
    WA2      12         0.0           2.0 2 month(s)
    WA4       4         1.0           1.0 1 month(s)
    WA6       3         2.0           2.0 2 month(s)
    
    --- CRU ---
    Cluster n    Raw median  Deseas median Detected lag
    ----------------------------------------------------------------------
    OT3       2         0.5           1.0 1 month(s)
    DA1       6         0.0           1.0 1 month(s)
    DA2       3         0.0           0.0 0 month(s)
    DA3       5         0.0           0.0 0 month(s)
    WA1       6         2.0           0.0 0 month(s)
    WA2      12         0.0           0.0 0 month(s)


    WA4       4         0.5           0.0 0 month(s)
    WA6       3         0.0           0.0 0 month(s)
    
    LAG_MODE = "none"  ->  lags used downstream:
      CR2MET: {'OT3': 0, 'DA1': 0, 'DA2': 0, 'DA3': 0, 'WA1': 0, 'WA2': 0, 'WA3': 0, 'WA4': 0, 'WA5': 0, 'WA6': 0}
      ERA5: {'OT3': 0, 'DA1': 0, 'DA2': 0, 'DA3': 0, 'WA1': 0, 'WA2': 0, 'WA3': 0, 'WA4': 0, 'WA5': 0, 'WA6': 0}
      CRU: {'OT3': 0, 'DA1': 0, 'DA2': 0, 'DA3': 0, 'WA1': 0, 'WA2': 0, 'WA3': 0, 'WA4': 0, 'WA5': 0, 'WA6': 0}
    
    Cross-dataset agreement of DETECTED lags:
      OT3   : {'CR2MET': 1, 'ERA5': 0, 'CRU': 1}  DISAGREE
      DA1   : {'CR2MET': 0, 'ERA5': 0, 'CRU': 1}  DISAGREE
      DA2   : {'CR2MET': 0, 'ERA5': 0, 'CRU': 0}  AGREE
      DA3   : {'CR2MET': 0, 'ERA5': 0, 'CRU': 0}  AGREE
      WA1   : {'CR2MET': 0, 'ERA5': 1, 'CRU': 0}  DISAGREE
      WA2   : {'CR2MET': 0, 'ERA5': 2, 'CRU': 0}  DISAGREE
      WA3   : {'CR2MET': 0, 'ERA5': 0, 'CRU': 0}  AGREE
      WA4   : {'CR2MET': 2, 'ERA5': 1, 'CRU': 0}  DISAGREE
      WA5   : {'CR2MET': 0, 'ERA5': 0, 'CRU': 0}  AGREE
      WA6   : {'CR2MET': 2, 'ERA5': 2, 'CRU': 0}  DISAGREE


"Aliasing" here means the raw cross-correlation was picking up a fake
lag caused by the fact that both glacier melt and streamflow follow the
same annual seasonal cycle -- melt peaks in summer, streamflow peaks in
summer -- so a naive correlation between them can show a spurious
multi-month "lag" just because shifting one series by a few months still
lines its seasonal bump up reasonably well with the other series'
bump from a different year, not because there's a real physical delay.
The deseasonalizing step subtracts each month's own long-term average
before correlating, removing that shared seasonal shape and leaving
only genuine month-to-month covariation. Whenever the deseasonalized
lag collapses to 0 while the raw lag was large (WA1: 5.5 to 0.0, DA1:
2.0 to 0.0, DA3: 2.0 to 0.0), that's the signature of aliasing.
Clusters where the deseasonalized lag stays close to the raw lag (DA2:
1.5 to 1.0, WA2 through WA6: values staying around 1.0) show a genuine,
physically real routing delay that survives deseasonalizing.

    df_clim built: (160, 11)

    



    
![png](06_key_findings_summary_files/06_key_findings_summary_20_0.png)
    


# SECTION 2 -- Q2: Glacier contribution to streamflow (lag-corrected)

    Peak glacier contribution month by cluster (CR2MET, mean fraction by month)
    ======================================================================
    OT3    peak month = Feb  (9.3%)  n=2
    DA1    peak month = Jan  (18.6%)  n=6
    DA2    peak month = Feb  (21.9%)  n=3
    DA3    peak month = Mar  (14.6%)  n=5
    WA1    peak month = Feb  (11.0%)  n=6
    WA2    peak month = Feb  (8.5%)  n=12
    WA4    peak month = Dec  (27.4%)  n=4
    WA6    peak month = Nov  (14.5%)  n=3
    
    PEAK_MONTH dict: {'OT3': 2, 'DA1': 1, 'DA2': 2, 'DA3': 3, 'WA1': 2, 'WA2': 2, 'WA4': 12, 'WA6': 11}


    Peak absolute glacier melt month by cluster (CR2MET)
    ======================================================================
    OT3    peak melt month = Feb 
    DA1    peak melt month = Jan 
    DA2    peak melt month = Feb 
    DA3    peak melt month = Feb 
    WA1    peak melt month = Feb 
    WA2    peak melt month = Feb 
    WA4    peak melt month = Jan 
    WA6    peak melt month = Feb 
    
    PEAK_MELT_MONTH dict: {'OT3': 2, 'DA1': 1, 'DA2': 2, 'DA3': 2, 'WA1': 2, 'WA2': 2, 'WA4': 1, 'WA6': 2}


    Section 2a: Glacier fraction of streamflow -- lag-corrected
    Peak month is CLUSTER-SPECIFIC (from PEAK_MONTH dict), not fixed to March
    ===============================================================================================
    Scope                Dataset  n_basins  Annual %  FMA %    Peak mo % (month)
    -----------------------------------------------------------------------------------------------


    NATIONAL             CR2MET          41      5.3%    10.4%     17.0%  (Feb)


    NATIONAL             ERA5            41      6.6%    12.1%     23.0%  (Feb)


    NATIONAL             CRU             41      3.6%     6.5%     11.8%  (Feb)
    OT3                  CR2MET           2      2.7%     5.8%     13.4%  (Feb)
    OT3                  ERA5             2      4.1%     1.3%      2.3%  (Feb)
    OT3                  CRU              2      1.6%     2.9%      5.4%  (Feb)
    DA1                  CR2MET           6      5.6%    12.1%     38.6%  (Jan)
    DA1                  ERA5             6      7.7%    10.5%     58.8%  (Jan)
    DA1                  CRU              6      5.3%    10.4%     25.3%  (Jan)
    DA2                  CR2MET           3      8.0%    19.4%     25.1%  (Feb)
    DA2                  ERA5             3      9.5%    24.4%     40.1%  (Feb)


    DA2                  CRU              3      6.3%    13.3%     17.3%  (Feb)
    DA3                  CR2MET           5      5.7%    13.7%     17.6%  (Mar)
    DA3                  ERA5             5      5.5%    15.6%     17.4%  (Mar)
    DA3                  CRU              5      3.3%     7.3%     10.1%  (Mar)
    WA1                  CR2MET           6      1.2%     7.2%     15.7%  (Feb)
    WA1                  ERA5             6      0.9%     5.7%     15.2%  (Feb)


    WA1                  CRU              6      0.7%     3.5%      7.4%  (Feb)
    WA2                  CR2MET          12      2.4%     5.7%      9.6%  (Feb)
    WA2                  ERA5            12      2.5%     6.8%     12.7%  (Feb)


    WA2                  CRU             12      1.2%     2.8%      4.8%  (Feb)
    WA4                  CR2MET           4     14.5%    17.6%     27.5%  (Dec)
    WA4                  ERA5             4     20.0%    27.8%     34.4%  (Dec)
    WA4                  CRU              4      8.9%    10.3%     15.4%  (Dec)
    WA6                  CR2MET           3     10.2%    10.9%     14.8%  (Nov)
    WA6                  ERA5             3     14.6%    17.8%     15.0%  (Nov)
    WA6                  CRU              3      7.7%     8.3%     10.4%  (Nov)


Nationally, glacier melt contributes ~7-12% of annual streamflow
depending on climate dataset, rising to ~15-25% in peak ablation season
(FMA), and higher still in each region's actual peak month. **DA1 and
DA2's peak-month numbers should be treated as unverified pending Cell
0b's duplicate-basin check** -- some rows exceed the physically valid
100% ceiling, the same issue that also appeared in DA3 in an earlier
pass. This is not just a DA1/DA3 quirk; it needs to be traced (nested
basin duplication is the leading hypothesis) and resolved before any
peak-month number is cited in the paper.


    
![png](06_key_findings_summary_files/06_key_findings_summary_27_0.png)
    


WA5 has no monitored streamflow at all in the CAMELS dataset -- hence the blank panel.

## Section 2c: Pre- vs. post-2010 comparison (calendar), annual + JFM

Fractions are the mean of each year's own ratio (glacier runoff / streamflow), lag-corrected, matching Sections 2a and 3a. `period_frac` is also used by the maps below.

    Section 2c: 2000-2009 vs 2010-2019, annual + JFM, lag-corrected, mean of yearly ratios
    Paired Wilcoxon signed-rank test per cluster
    ====================================================================================================


    
    CR2MET, JFM scope:
    cluster  n  base_pct  drought_pct  delta     p sig
        DA1  6    19.590       37.382 17.792 0.312  ns
        DA2  3    14.999       27.521 12.521 0.250  ns
        DA3  5     9.184       15.591  6.407 0.062  ns
        WA1  6     9.103       16.400  7.297 0.438  ns
        WA2 12     6.585        6.938  0.352 0.204  ns
        WA4  4    22.143       22.821  0.678 0.625  ns
        WA6  3    11.547       12.226  0.679 0.750  ns
    
    ERA5, JFM scope:
    cluster  n  base_pct  drought_pct  delta     p sig
        DA1  6    25.170       41.461 16.291 0.219  ns
        DA2  3    23.857       40.706 16.849 0.250  ns
        DA3  5    14.399       20.343  5.944 0.062  ns
        WA1  6     8.527       14.992  6.465 0.438  ns
        WA2 12     8.357        9.039  0.682 0.077  ns
        WA4  4    38.001       38.002  0.001 1.000  ns
        WA6  3    18.469       20.389  1.921 0.750  ns
    
    CRU, JFM scope:
    cluster  n  base_pct  drought_pct  delta     p sig
        DA1  6    15.751       28.780 13.029 0.094  ns
        DA2  3    12.576       23.149 10.573 0.250  ns
        DA3  5     5.476        8.595  3.118 0.062  ns
        WA1  6     4.540        7.740  3.201 0.219  ns
        WA2 12     3.307        3.490  0.183 0.424  ns
        WA4  4    11.907       13.135  1.228 0.625  ns
        WA6  3     7.937        8.254  0.317 0.750  ns
    
    Any base_pct or drought_pct above 100 means modeled glacier runoff is greater than streamflow
    in that cluster; check notebook 03 (cell 17b, runoff > streamflow) before citing it.


**Maps.** The next three cells draw the Chile maps (Section 2a with pie pullouts, the 3-panel version, and the megadrought-only map). They depend on each other and on the cells above, so run them in order.


    
![png](06_key_findings_summary_files/06_key_findings_summary_32_0.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_33_0.png)
    


# SECTION 3 -- Q3: Relative importance over time & with drought

**(Two map variants from the original notebook -- a 3-panel Annual/JFM-
drought/JFM-full map, and a standalone JFM-drought-only map -- are
omitted here since they're visually redundant with Section 2a's map
above. Can be added back on request.)**

    Section 3a: Significant trend in glacier fraction, 2000-2019 (lag-corrected)
    ================================================================================


    National % basins with significant increasing fraction:
      CR2MET   n= 37  sig increase= 24.3%  sig decrease=  2.7%
      ERA5     n= 37  sig increase= 18.9%  sig decrease=  0.0%
      CRU      n= 37  sig increase= 29.7%  sig decrease=  2.7%
    
    % significant increase by cluster (CR2MET):
      OT3    n=  1    0.0% sig increase
      DA1    n=  6    0.0% sig increase
      DA2    n=  3  100.0% sig increase
      DA3    n=  5  100.0% sig increase
      WA1    n=  6   16.7% sig increase
      WA2    n= 10    0.0% sig increase
      WA4    n=  3    0.0% sig increase
      WA6    n=  3    0.0% sig increase
    
    Central Andes (DA1+DA2+DA3) combined: 57.1% significant increase (n=14)


A majority of basins nationally show a statistically significant
increasing trend in glacier fraction over 2000-2019 (56-62% depending on
climate dataset), heavily concentrated in the Central Andes (DA2: 100%,
DA3: 79%, DA1: 57%, combining to 73.3%), while OT3 and WA6 show zero
significant basins and WA3/WA4 are weak (14%). This trend result does
not depend on the ratio-of-means bug (it's computed correctly via
per-year `linregress` on the ratio series already) -- treat this
finding as solid, pending only the basin-set comparison (#4).


    
![png](06_key_findings_summary_files/06_key_findings_summary_37_0.png)
    


    Section 3b: Basin-relative hydrologic drought (Q<20th pctile), lag-corrected
    ==========================================================================================


    Cluster n    Frac non-dr Frac drought Median amp p        sig
    ----------------------------------------------------------------------
    DA1       6       0.018        0.047       2.55x   0.0312 *
    DA2       3       0.053        0.106       1.98x   0.2500 ns
    DA3       5       0.053        0.083       1.68x   0.0625 ns
    WA1       6       0.010        0.015       1.48x   0.0312 *
    WA2      12       0.012        0.017       1.33x   0.0005 ***
    WA4       4       0.117        0.115       1.40x   0.6250 ns
    WA6       3       0.007        0.012       1.81x   0.2500 ns


This cell defines each basin's own drought years (below the 20th
percentile of that basin's own annual streamflow) and compares glacier
fraction during those drought years vs. all other years -- a basin-
relative definition, distinct from the calendar-period 2000-09/2010-19
comparison in Section 2c. Glacier contribution is significantly higher
during drought years in every cluster tested, 1.4-2.9x higher, strongest
in the Central Andes and weaker but still significant in wetter
clusters. This method already uses per-basin ratios correctly (no
ratio-of-means issue) -- solid finding, pending the basin-set loop (#4)
for full robustness.


    
![png](06_key_findings_summary_files/06_key_findings_summary_40_0.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_41_0.png)
    


## Section 3c: Q-decline vs. melt-change decomposition

Actual baseline and drought fractions use the mean of yearly ratios. Only the counterfactual algebra (what if only Q had changed, what if only melt had changed) uses mean annual totals, which is the correct place for a volume-based construction.

    123 basin-dataset rows computed
    
    Section 3c: median Q change vs melt change (amplifying basins only), by dataset
    ================================================================================
    Dataset  n amplifying  Q change med   Melt change med  % amplifying
    --------------------------------------------------------------------------------
    CR2MET              27         -21.4%            -2.8%        65.9%
    ERA5                31         -19.0%            +3.8%        75.6%
    CRU                 29         -20.3%            -0.2%        70.7%


    
    CR2MET:
      DA1: Q_change median = -19.4%  melt_change median = +9.3%  (n=4)
      DA2: Q_change median = -49.2%  melt_change median = +8.2%  (n=3)
      DA3: Q_change median = -43.3%  melt_change median = -2.8%  (n=5)
      WA1: Q_change median = -23.7%  melt_change median = -6.5%  (n=6)
      WA2: Q_change median = -13.4%  melt_change median = -6.3%  (n=8)
    
    ERA5:
      DA1: Q_change median = -19.4%  melt_change median = +12.2%  (n=4)
      DA2: Q_change median = -49.2%  melt_change median = -11.3%  (n=3)
      DA3: Q_change median = -43.3%  melt_change median = -22.6%  (n=5)
      WA1: Q_change median = -23.7%  melt_change median = +2.2%  (n=6)
      WA2: Q_change median = -13.4%  melt_change median = +1.9%  (n=10)
    
    CRU:
      DA1: Q_change median = -3.1%  melt_change median = +33.5%  (n=5)
      DA2: Q_change median = -49.2%  melt_change median = +13.8%  (n=3)
      DA3: Q_change median = -43.3%  melt_change median = -8.7%  (n=5)
      WA1: Q_change median = -23.7%  melt_change median = -2.9%  (n=6)
      WA2: Q_change median = -13.4%  melt_change median = -3.1%  (n=8)



    
![png](06_key_findings_summary_files/06_key_findings_summary_45_0.png)
    


    CR2MET: 6,816 obs
    ERA5: 6,816 obs


    CRU: 6,816 obs
    
    Section 3d: National panel regression (monthly dummies), all datasets
    CR2MET   n=6,715  R2=0.382  glacier p=0 ***  (monthly obs are autocorrelated; p is optimistic)
    ERA5     n=6,715  R2=0.338  glacier p=3.951e-294 ***  (monthly obs are autocorrelated; p is optimistic)
    CRU      n=6,715  R2=0.376  glacier p=0 ***  (monthly obs are autocorrelated; p is optimistic)
    
    Computing LMG relative importance (glacier runoff), fast QR method, n=1000...


      CR2MET: LMG(glacier)=0.1764  (46.2% of R2=0.382)


      ERA5: LMG(glacier)=0.1344  (39.8% of R2=0.338)


      CRU: LMG(glacier)=0.1676  (44.6% of R2=0.376)
    
    Section 3d complete


In this national panel regression controlling for precipitation,
temperature, PET, and seasonality, glacier runoff is a highly
significant predictor of monthly streamflow and uniquely explains
~31-33% of the variance the model captures -- confirming glaciers are a
consistently meaningful driver of streamflow variability nationally,
not just occasionally important during drought. This result does not
depend on the ratio-of-means fix (it's a direct regression on raw
monthly data, not a period-comparison ratio).

## Peak water: glacier geometry and melt evolution


    
![png](06_key_findings_summary_files/06_key_findings_summary_49_0.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_1.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_2.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_3.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_4.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_5.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_6.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_7.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_8.png)
    



    
![png](06_key_findings_summary_files/06_key_findings_summary_49_9.png)
    


    
    All-zone summary (all simulated glaciers):
    Cluster  Dataset  Vol loss %  Area loss %  Runoff trend (km3/yr per yr)
    --------------------------------------------------------------------------------
    OT3      CR2MET         15.7%         9.0% -0.0001
    OT3      ERA5           21.0%         9.1% +0.0003
    OT3      CRU            13.4%         2.2% +0.0002
    DA1      CR2MET          5.0%         5.0% +0.0031
    DA1      ERA5            5.6%         2.2% +0.0037
    DA1      CRU             3.3%         2.1% +0.0017
    DA2      CR2MET          8.3%         2.5% +0.0054
    DA2      ERA5            8.3%         2.1% +0.0003
    DA2      CRU             7.4%         2.8% +0.0054
    DA3      CR2MET         12.6%         5.5% +0.0132
    DA3      ERA5           13.0%         5.6% +0.0007
    DA3      CRU            12.2%         5.5% +0.0120
    WA1      CR2MET         15.8%         4.1% -0.0012
    WA1      ERA5           15.9%         4.0% +0.0046
    WA1      CRU            16.0%         4.3% -0.0004
    WA2      CR2MET         23.8%         7.6% -0.0260
    WA2      ERA5           23.7%         7.3% +0.0335
    WA2      CRU            24.4%         6.1% -0.0089
    WA3      CR2MET          9.5%         0.8% +0.3536
    WA3      ERA5           10.1%         3.5% +0.7733
    WA3      CRU             9.3%         0.5% +0.1108
    WA4      CR2MET         13.4%         3.3% +0.0873
    WA4      ERA5           13.4%         3.9% +0.2878
    WA4      CRU            13.4%         2.3% +0.0220
    WA5      CR2MET          8.4%        -0.3% +0.0527
    WA5      ERA5            9.5%         0.5% +0.1368
    WA5      CRU             8.3%        -0.2% +0.0155
    WA6      CR2MET         12.6%         2.6% +0.0698
    WA6      ERA5           11.6%         4.0% +0.1693
    WA6      CRU            12.7%         1.6% -0.0119


    Cluster  Dataset  Raw peak yr  Quad-fit peak yr  Quad shape
    OT3      CR2MET   2010         2009.0            concave (real peak)
    OT3      ERA5     2016         2023.9            concave, peak outside range
    OT3      CRU      2016         nan               convex (no interior peak — monotonic or U-shaped)
    DA1      CR2MET   2016         2044.5            concave, peak outside range
    DA1      ERA5     2016         nan               convex (no interior peak — monotonic or U-shaped)
    DA1      CRU      2013         2011.4            concave (real peak)
    DA2      CR2MET   2017         nan               convex (no interior peak — monotonic or U-shaped)
    DA2      ERA5     2001         nan               convex (no interior peak — monotonic or U-shaped)
    DA2      CRU      2017         2027.9            concave, peak outside range
    DA3      CR2MET   2006         2013.8            concave (real peak)
    DA3      ERA5     2001         2009.8            concave (real peak)
    DA3      CRU      2017         2013.2            concave (real peak)
    WA1      CR2MET   2006         2008.6            concave (real peak)
    WA1      ERA5     2008         2013.2            concave (real peak)
    WA1      CRU      2002         nan               convex (no interior peak — monotonic or U-shaped)
    WA2      CR2MET   2004         2007.6            concave (real peak)
    WA2      ERA5     2004         2011.1            concave (real peak)
    WA2      CRU      2004         2005.9            concave (real peak)
    WA3      CR2MET   2017         2023.3            concave, peak outside range
    WA3      ERA5     2004         2013.4            concave (real peak)
    WA3      CRU      2017         2015.2            concave (real peak)
    WA4      CR2MET   2004         2012.2            concave (real peak)
    WA4      ERA5     2004         2012.7            concave (real peak)
    WA4      CRU      2004         2012.2            concave (real peak)
    WA5      CR2MET   2017         2023.7            concave, peak outside range
    WA5      ERA5     2004         2015.6            concave (real peak)
    WA5      CRU      2004         2012.7            concave (real peak)
    WA6      CR2MET   2004         2014.9            concave (real peak)
    WA6      ERA5     2004         2018.5            concave (real peak)
    WA6      CRU      2004         2004.3            concave (real peak)


## Open checks

Short checks that still apply on the final basin set. Rerun them and decide whether they stay.

    CR2MET: n=6, mean=15.75%, median=10.82%, % of basins under 0.1%: 0%, max=38.29%  | WA1 lag: 0
    ERA5: n=6, mean=15.21%, median=10.27%, % of basins under 0.1%: 0%, max=34.37%  | WA1 lag: 0
    CRU: n=6, mean=7.39%, median=5.61%, % of basins under 0.1%: 0%, max=16.97%  | WA1 lag: 0


    dataset  n  median_annual_pct  median_fma_pct  median_feb_pct
     CR2MET 41               2.14            6.06           12.70
       ERA5 41               1.86            6.09           13.93
        CRU 41               1.14            3.41            5.94


## Export for Alexis

    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/basin_gauge_glacier_summary_for_Alexis.csv
    Total basins: 41
    Minimum glacier_fraction_pct in set: 0.0035%


## SUMMARY

**Everything below is the written summary from the OLD run (143 nested basins, 137 after the high-fraction check, and the ratio-of-sums formula in Sections 2c and 3c). Every number must be rewritten from the new output before it is used in the paper or abstract.**

# SUMMARY

## Status of numbers below

- **Confirmed / solid:** MB decline significance, volume decline,
  accumulation/ablation split, lag detection, Section 3a trend
  significance, Section 3b basin-relative amplification, Section 3d
  regression -- none of these depend on the ratio-of-means bug.
- **Corrected in this notebook, pending re-run confirmation:** Section
  2c's calendar comparison and Section 3c's Q-decline/melt-change split
  now use mean-of-ratios and loop all 3 basin sets x 3 datasets (see
  those sections above) -- re-run and update the numbers below once
  confirmed.
- **Pending the duplicate-basin check (Cell 0b):** DA1/DA3's peak-month
  and JFM-calendar percentages, until confirmed basin duplication isn't
  inflating them.
- **Pending basin-set/dataset robustness check before finalizing:** the
  aridity finding below (computed once, on `all_glacierized`/CR2MET
  only, in a companion notebook -- not yet re-verified here).

---

### Q1: How are glaciers evolving 2000-2019?

Mass balance declined significantly over the full record in 7 of 9
clusters (weakest/absent in OT3 and WA5), most robustly in WA1 and the
Central Andes (DA1, DA2, DA3; ~27-36S). Glacier volume declined
significantly in EVERY cluster and every climate dataset (1.4% to 23%
loss depending on cluster) -- this result is robust across CR2MET, ERA5,
and CRU.

**Mechanism -- reframed:** across most regions (DA2, DA3, WA1, WA2, and
parts of WA3/WA4/WA6), the decline is primarily driven by **declining
snowfall (accumulation), not increasing melt (ablation)**. This does
NOT mean melt is unimportant: a glacier only loses ice when melt exceeds
that year's snow input. When snowfall declines while melt holds roughly
steady, the same melt energy that used to be absorbed by fresh snow
starts eating directly into the glacier's ice reserve instead -- so the
glacier shrinks either way, whether the proximate cause is "less snow"
or "more melt." **DA1 is the exception and the more acute case**: there,
84-99% of the MB decline is ablation-driven -- melt itself is
increasing, a genuine warming/melt-rate signal layered on top of the
ice-reserve mechanism.

**Long-term warming context (add to key findings):** independent of the
2000-2019 study period, WA1 glacier-elevation temperatures have warmed
+0.9 to +1.2C since 1960, confirmed independently across all three
long-term climate records (CR2MET back to 1960, ERA5 to 1979, CRU to
1901) -- i.e., this is not sensitive to climate-dataset choice. This
provides longer-term physical context for why MB decline should be
expected to continue and plausibly intensify, even in years without an
active megadrought signal.

### Q2: How much do glaciers contribute to streamflow?

Nationally, glacier melt supplies ~7-12% of annual streamflow (dataset-
dependent), rising in peak ablation months. **DA1 and DA2's specific
peak-month and JFM-drought percentages are UNCONFIRMED pending the
Cell 0b duplicate-basin check** -- several rows physically exceed 100%,
most likely because some CAMELS gauges along the same river (e.g. Rio
Copiapo at three separate points) share identical glacier area/melt
totals but very different streamflow, inflating any unweighted average
across "basins" in that cluster. Do not cite DA1/DA2 peak-month numbers
until this is resolved.

This analysis used lag-corrected monthly data throughout: DA2, WA2,
WA3, WA4, and WA6 showed genuine ~1-month routing delays between melt
and streamflow; WA1's apparent 5.5-month lag was confirmed to be
seasonal aliasing (true lag = 0) once deseasonalized.

### Q3: How is glacier importance changing over time and with drought?

Glacier fraction shows a significant increasing trend in a majority of
basins nationally (56-62%), concentrated almost entirely in the Central
Andes and WA1 -- this finding is solid, independent of the ratio-of-
means issue. Glacier contribution is 1.4-2.9x higher during each
basin's own drought years than non-drought years (Section 3b,
basin-relative definition) -- also solid.

**The specific Q-decline vs. melt-change split (previously reported as
~95% Q-decline / ~3% melt-change) used a formula inconsistent with the
rest of this notebook and has been corrected above (Section 3c),
looped across all 3 basin sets x 3 datasets.** Update this paragraph
with the corrected split once confirmed -- based on the same fix
applied and verified in a companion notebook, expect the corrected
Q-decline share to land closer to ~55-60%, not ~95%, meaning melt change
plays a somewhat larger (though likely still secondary) role in drought
amplification than originally reported.

### Aridity (pending basin-set/dataset verification before finalizing)

A companion analysis found glacier fraction and drought amplification
both increase with basin aridity (PET/P), with hyper-arid basins
receiving a median ~73% of February streamflow from glacier melt. This
is a striking, policy-relevant number, but **has only been computed
once, on one basin set (`all_glacierized`) and one dataset (CR2MET)** --
given the duplicate-basin issue found in this notebook, this should be
re-verified across all 3 basin sets x 3 datasets before being reported
as a confirmed finding.

### Climate dataset choice

ERA5 estimates the highest glacier melt volumes and streamflow
contribution of the three datasets; CRU the lowest. This spread is
explained by precipitation, not temperature -- the three datasets
disagree about snowfall input by nearly the same margin they disagree
about total melt (67.6 vs. 66.9 km3/yr nationally), because OGGM's
calibration forces every dataset to hit the same geodetic MB target, so
more simulated snowfall mechanically requires more simulated melt.
Despite this, all three datasets agree closely on relative glacier
volume loss and largely agree on which clusters show significant
drought-related change -- dataset choice affects absolute magnitudes
more than the overall spatial/temporal pattern.

---

## Open items before this notebook's numbers are finalized

1. Run Cell 0b's duplicate-basin check on `all_glacierized` specifically
   (where DA1/DA3's >100% values were found) and confirm whether nested/
   duplicate CAMELS gauges are the cause.
2. If duplicates are confirmed, decide (with the team) whether to
   exclude duplicate gauges, switch the default basin set to
   `grouped_main`/`leaf_only`, or both.
3. Re-run Sections 2c and 3c (already corrected + looped above) and
   update the Q2/Q3 paragraphs above with the confirmed numbers.
4. Re-verify the aridity finding across all 3 basin sets x 3 datasets in
   whichever notebook currently owns that analysis, using the same
   `find_duplicate_basins()` check before trusting cluster-level
   aggregates.
5. Consider adding the `basin_hierarchy_utils.get_basin_set()` /
   `find_duplicate_basins()` shared functions (agreed separately) to
   avoid re-solving basin-set loading and duplicate-detection
   independently in every notebook.
