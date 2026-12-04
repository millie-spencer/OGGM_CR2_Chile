# All-Chile Glacier Runoff Contribution to Streamflow

## Overview
This notebook quantifies glacier melt contributions to streamflow across Chile, comparing results across three OGGM climate forcing datasets.

## Methods summary

### Glacier-to-basin assignment
The basin set is built in `02_final_basin_set.ipynb` and read here (`Output/final_basin_set/`). RGI glacier centroids are placed in CAMELS-CL basins. Each glacier is in one basin at most, so nothing is double counted. The basins are the largest CAMELS-CL basins (not inside any other), and where a gauge fails the streamflow criteria the basins nested directly inside it are used instead. Glaciers outside every usable basin are left out of the streamflow fractions.

### Q completeness filter
Criteria are in `completeness_utils.py` and applied in notebook 02. Fractions are computed only for months where Q is non-NaN and > 0, and only over each basin's complete years.

### National totals
National totals are computed from the OGGM output for all simulated glaciers, with no streamflow needed. A second total for glaciers inside the final basins is printed next to it.

### Climate forcings
- **CR2MET** (~5 km): `run_output_2000_2019_hydro_TC_{cluster}.nc`
- **ERA5** (~30 km): `run_output_2000_2019_hydro_ERA5_{cluster}.nc`
- **CRU** (~55 km): `run_output_2000_2019_hydro_CRU_{cluster}.nc`

All three are calibrated against Hugonnet et al. (2021) geodetic mass balance. Melt volumes diverge despite identical 20-year mean SMB (accumulation-melt compensation).

### Glacier runoff definition
Glacier runoff = melt on glacier + liquid precipitation on glacier. NetCDF values are in **kg**: divide by `WATER_DENSITY` (1000 kg/m3) to get m3.

### Analysis period
2000-2019. NetCDF time axis starts at 1999 (spinup, `YEAR_OFFSET=1`).

    Cell 1 complete


    NetCDF availability:
      CR2MET  : all present
      ERA5    : all present
      CRU     : all present
    All 30 NetCDFs found


    CR2MET: melt=48.2  snowfall=31.7  liq_prcp=32.6 km³/yr


    ERA5: melt=72.7  snowfall=55.7  liq_prcp=29.8 km³/yr


    CRU: melt=27.4  snowfall=11.1  liq_prcp=20.6 km³/yr



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_3_3.png)
    


    CR2MET   OT3  : T=-2.44°C  P=522 mm/yr
    CR2MET   DA1  : T=-2.59°C  P=186 mm/yr
    CR2MET   DA2  : T=-0.95°C  P=710 mm/yr
    CR2MET   DA3  : T=2.62°C  P=1448 mm/yr
    CR2MET   WA1  : T=5.78°C  P=2753 mm/yr


    CR2MET   WA2  : T=5.10°C  P=3416 mm/yr
    CR2MET   WA3  : T=3.35°C  P=3165 mm/yr


    CR2MET   WA4  : T=2.38°C  P=1716 mm/yr
    CR2MET   WA5  : T=4.17°C  P=3841 mm/yr


    CR2MET   WA6  : T=3.32°C  P=2634 mm/yr
    ERA5     OT3  : T=4.79°C  P=770 mm/yr
    ERA5     DA1  : T=-3.47°C  P=294 mm/yr
    ERA5     DA2  : T=-2.15°C  P=950 mm/yr
    ERA5     DA3  : T=0.15°C  P=1466 mm/yr
    ERA5     WA1  : T=6.37°C  P=2087 mm/yr


    ERA5     WA2  : T=5.69°C  P=3488 mm/yr
    ERA5     WA3  : T=1.80°C  P=4557 mm/yr


    ERA5     WA4  : T=2.76°C  P=2575 mm/yr
    ERA5     WA5  : T=3.21°C  P=5409 mm/yr


    ERA5     WA6  : T=4.28°C  P=3713 mm/yr
    CRU      OT3  : T=1.65°C  P=239 mm/yr
    CRU      DA1  : T=1.56°C  P=235 mm/yr
    CRU      DA2  : T=-0.18°C  P=578 mm/yr


    CRU      DA3  : T=4.32°C  P=707 mm/yr
    CRU      WA1  : T=8.39°C  P=1519 mm/yr


    CRU      WA2  : T=6.25°C  P=1411 mm/yr
    CRU      WA3  : T=4.70°C  P=1879 mm/yr


    CRU      WA4  : T=4.84°C  P=1110 mm/yr
    CRU      WA5  : T=6.06°C  P=2494 mm/yr


    CRU      WA6  : T=5.18°C  P=2227 mm/yr



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_4_11.png)
    


    
    Summary — mean across all clusters:
             mean_temp_C  mean_prec_mmyr
    dataset                             
    CR2MET          2.07         2039.05
    CRU             4.28         1239.94
    ERA5            2.34         2531.01


Melt totals differ between products in the same order as precipitation (ERA5 > CR2MET > CRU), even though CRU is warmest. This does not mean melt is precipitation-driven: each glacier's melt factor (mu*) and temperature bias are calibrated so modeled mass balance matches the same geodetic 2000-2019 value, so a wetter product is forced to melt more to reach that balance. Raw temperature differences are absorbed by the calibration (see the height-gap test).

    mu_star summary across all WA1 glaciers:
    dataset  CR2MET    CRU   ERA5
    count     672.0  672.0  672.0
    mean       42.6   20.6   62.4
    std        39.0   23.8   45.0
    min         5.0    5.0    8.8
    25%        21.1   11.1   41.5
    50%        33.7   16.3   49.7
    75%        52.7   24.6   66.7
    max       543.4  535.6  558.6
    
    Mean mu_star per dataset:
    dataset
    CR2MET    42.6
    CRU       20.6
    ERA5      62.4
    dtype: float64
    
    Ratio ERA5/CR2MET: 2.05
    Ratio CRU/CR2MET:  0.64



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_6_1.png)
    


    Dataset  Cluster Snowfall   Liq precip Total precip Rain %  
    ------------------------------------------------------------
    CR2MET   OT3          0.01       0.00         0.01     10.2%
    CR2MET   DA1          0.05       0.01         0.06     10.1%
    CR2MET   DA2          0.17       0.01         0.18      6.9%
    CR2MET   DA3          0.45       0.10         0.56     18.7%
    CR2MET   WA1          0.62       0.33         0.95     35.0%
    CR2MET   WA2          3.41       3.07         6.48     47.4%
    CR2MET   WA3         12.60      15.34        27.94     54.9%
    CR2MET   WA4          7.19       5.51        12.69     43.4%
    CR2MET   WA5          1.92       2.88         4.80     60.0%


    CR2MET   WA6          5.31       5.33        10.64     50.1%
    ERA5     OT3          0.01       0.00         0.01      6.8%
    ERA5     DA1          0.09       0.01         0.09      5.8%
    ERA5     DA2          0.23       0.01         0.25      5.0%
    ERA5     DA3          0.51       0.03         0.54      5.2%
    ERA5     WA1          0.54       0.14         0.69     21.1%
    ERA5     WA2          4.15       2.35         6.49     36.1%
    ERA5     WA3         26.01      12.23        38.23     32.0%
    ERA5     WA4         12.38       5.42        17.80     30.5%
    ERA5     WA5          3.89       2.95         6.83     43.1%


    ERA5     WA6          7.89       6.69        14.58     45.9%
    CRU      OT3          0.00       0.00         0.00      6.8%
    CRU      DA1          0.06       0.01         0.07     10.9%
    CRU      DA2          0.13       0.02         0.15     10.9%
    CRU      DA3          0.22       0.06         0.27     20.4%
    CRU      WA1          0.32       0.17         0.49     35.2%
    CRU      WA2          1.30       1.18         2.48     47.6%
    CRU      WA3          3.15       8.86        12.01     73.8%
    CRU      WA4          2.78       3.60         6.37     56.4%
    CRU      WA5          0.83       1.84         2.67     68.7%


    CRU      WA6          2.34       4.86         7.20     67.5%


    RGI glaciers: 13246


    CAMELS gauges: 516
    Final basins: 41 | glaciers assigned: 6286


    
    Loading daily Q data...


    
    Basins for the streamflow fraction analysis: 41 (all pass completeness)
    Glaciers in these basins: 6,286 | area: 6,938 km2
    gauge_id                          gauge_name        lat zone  n_pre2010  n_post2010  n_complete  passes
     1001002            Rio Caquena En Vertedero -18.079043  N/C          5           4           9    True
     1021002        Rio Guallatire En Guallatire -18.433000  N/C          8           7          15    True
     2101001       Rio Loa Antes Represa Lequena -21.220800  N/C          8           8          16    True
     2103001       Rio San Pedro En Parshall N"1 -21.891500  N/C          6           5          11    True
     3404001           Rio Jorquera En Vertedero -27.910578  N/C         10           6          16    True
     3820003           Rio Huasco En Santa Juana -29.078409  N/C         10           8          18    True
     4323001              Rio Elqui En Almendral -30.093794  N/C         10           5          15    True
     4503001  Rio Hurtado En Angostura De Pangue -30.485380  N/C         10           7          17    True
     5410002       Rio Aconcagua En Chacabuquito -32.957856  N/C         10           8          18    True
     5722002        Rio Mapocho En Los Almendros -33.213200  N/C         10           8          18    True
     5710001             Rio Maipo En El Manzano -33.742025  N/C         10           8          18    True
     6006001                Rio Pangal En Pangal -34.169165  N/C          7           8          15    True
     6003001 Rio Cachapoal 5 Km. Aguas Abajo Jun -34.473724  N/C          7           6          13    True
     6013001    Rio Claro En Hacienda Las Nieves -34.566033  N/C          8           6          14    True
     6028001   Rio Tinguiririca Bajo Los Briones -34.775001  N/C          8           5          13    True
     7123001           Rio Mataquito En Licanten -35.263446  N/C          9           7          16    True
     7383001                  Rio Maule En Forel -36.010806  N/C         10           6          16    True
     8141001                Rio Itata En Coelemu -36.816183  N/C          8           4          12    True
     8394001         Rio Biobio En Desembocadura -37.852283  N/C          8           4          12    True
     9140001               Rio Cautin En Almagro -38.606436    S          8           3          11    True
     9437002       Rio Tolten En Teodoro Schmidt -38.955263    S          9           9          18    True
    10122003        Rio Calle Calle En Pupunahue -39.744808    S          3           9          12    True
    10311001                  Rio Bueno En Bueno -40.204574    S          8           6          14    True
    10328001         Rio Pilmaiquen En San Pablo -40.581650    S          6           8          14    True
    10364001               Rio Rahue En Forrahue -41.009133    S          7           4          11    True
    10414001           Rio Maullin En Las Quemas -41.141433    S          9           8          17    True
    10432002    Rio Chamiza Ante Junta Rio Chico -41.376700    S          6           6          12    True
    10523002        Rio Puelo En Carrera Basilio -42.081801    S          7           7          14    True
    10704002 Rio Futaleufu Ante Junta Rio Malito -42.829033    S          8           2          10    True
    11040001      Rio Palena Bajo Junta Rosselot -43.899417    S          7           5          12    True
    11143001     Rio Cisnes Antes Junta Rio Moro -44.500179    S          5           7          12    True
    11147002     Rio Grande En Carretera Austral -44.565530    S          3           6           9    True
    11143002     Rio Moro Antes Junta Rio Cisnes -44.726600    S          8           7          15    True
    11342001           Rio Aysen En Puerto Aysen -45.678080    S          5           9          14    True
    11545000                Rio Baker Bajo ÑAdis -46.768213    S          5           4           9    True
    11711000    Rio Pascua Ante Junta Rio Quetru -48.442483    S          5           6          11    True
    12289001        Rio Serrano En Desembocadura -51.041587    S          9           6          15    True
    12291001           Rio Prat En Desembocadura -51.473000    S          3           8          11    True
    12452001          Rio Perez En Desembocadura -52.322640    S          7           8          15    True
    12448001           Rio Grande En Isla Riesco -52.945240    S          9           3          12    True
    12582001       Rio San Juan En Desembocadura -53.580900    S         10           8          18    True


    plot_basin_glacier_assignment() defined — call with any gauge_id


    plot_study_area_assignments() defined — call with a list of gauge_ids


    Loading CR2MET...
      CR2MET: all 10 clusters loaded
    Loading ERA5...
      ERA5: all 10 clusters loaded
    Loading CRU...


      CRU: all 10 clusters loaded
    
    CR2MET WA1 time axis (raw): [1999. 2000. 2001. 2002. 2003.]
    YEAR_OFFSET=1: index 1 = year 2000
    Melt shape: (24, 12, 678)
    All datasets loaded


    OGGM simulation vs streamflow analysis coverage:
    
    Zone    OGGM area (km2)   In final basins (km2)   Coverage %  Glaciers in basins
    OT3                 13.2                     1.8       13.9%  8
    DA1                148.1                    41.4       27.9%  133
    DA2                253.9                   253.5       99.8%  196
    DA3                390.6                   274.8       70.4%  396
    WA1                307.9                   306.9       99.7%  669
    WA2               1737.9                   804.2       46.3%  1729
    WA3              10946.5                  1470.1       13.4%  107
    WA4               6474.0                  3246.1       50.1%  2995
    WA5               2588.7                     0.0        0.0%  0
    WA6               4638.4                   538.7       11.6%  53
    
    TOTAL            27499.4                  6937.5       25.2%  6286
    
    National totals use all OGGM output; streamflow fractions use only the final basins.


    extract_basin_outputs(), water_year() and paired_months() defined
    Quick test — Tolten (9437002, final basin containing Allipen), CR2MET...
      Glaciers in basin: 197
      Mean annual glacier runoff: 0.3359 km3/yr
      Glacier area (2000): 82.4 km2


    Computing national totals from NetCDFs...


      CR2MET: melt=48.2  liq_prcp=32.6  total=80.8 km³/yr


      ERA5: melt=72.7  liq_prcp=29.8  total=102.5 km³/yr


      CRU: melt=27.4  liq_prcp=20.6  total=48.0 km³/yr



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_14_4.png)
    


    
    Dataset     Melt        Liq precip  Total       Rain %
    CR2MET           48.20       32.58       80.79  40.3%
    ERA5             72.71       29.82      102.53  29.1%
    CRU              27.43       20.59       48.02  42.9%


    
    ========== CR2MET (41 gauges) ==========
      [  1/41] 1001002 Rio Caquena En Vertedero         ... 

    frac=3.0%
      [  2/41] 10122003 Rio Calle Calle En Pupunahue     ... 

    frac=1.4%
      [  3/41] 1021002 Rio Guallatire En Guallatire     ... 

    frac=2.4%
      [  4/41] 10311001 Rio Bueno En Bueno               ... 

    frac=0.4%
      [  5/41] 10328001 Rio Pilmaiquen En San Pablo      ... 

    frac=0.0%
      [  6/41] 10364001 Rio Rahue En Forrahue            ... 

    frac=0.0%
      [  7/41] 10414001 Rio Maullin En Las Quemas        ... 

    frac=0.3%
      [  8/41] 10432002 Rio Chamiza Ante Junta Rio Chico ... 

    frac=2.1%
      [  9/41] 10523002 Rio Puelo En Carrera Basilio     ... 

    frac=5.0%
      [ 10/41] 10704002 Rio Futaleufu Ante Junta Rio Mal ... 

    frac=3.3%
      [ 11/41] 11040001 Rio Palena Bajo Junta Rosselot   ... 

    frac=5.2%
      [ 12/41] 11143001 Rio Cisnes Antes Junta Rio Moro  ... 

    frac=0.5%
      [ 13/41] 11143002 Rio Moro Antes Junta Rio Cisnes  ... 

    frac=0.5%
      [ 14/41] 11147002 Rio Grande En Carretera Austral  ... 

    frac=8.5%
      [ 15/41] 11342001 Rio Aysen En Puerto Aysen        ... 

    frac=2.9%
      [ 16/41] 11545000 Rio Baker Bajo ÑAdis             ... 

    frac=23.2%
      [ 17/41] 11711000 Rio Pascua Ante Junta Rio Quetru ... 

    frac=34.7%
      [ 18/41] 12289001 Rio Serrano En Desembocadura     ... 

    frac=29.8%
      [ 19/41] 12291001 Rio Prat En Desembocadura        ... 

    frac=0.1%
      [ 20/41] 12448001 Rio Grande En Isla Riesco        ... 

    frac=0.8%
      [ 21/41] 12452001 Rio Perez En Desembocadura       ... 

    frac=0.1%
      [ 22/41] 12582001 Rio San Juan En Desembocadura    ... 

    frac=0.1%
      [ 23/41] 2101001 Rio Loa Antes Represa Lequena    ... 

    frac=3.7%
      [ 24/41] 2103001 Rio San Pedro En Parshall N"1    ... 

    frac=0.5%
      [ 25/41] 3404001 Rio Jorquera En Vertedero        ... 

    frac=9.3%
      [ 26/41] 3820003 Rio Huasco En Santa Juana        ... 

    frac=18.2%
      [ 27/41] 4323001 Rio Elqui En Almendral           ... 

    frac=1.1%
      [ 28/41] 4503001 Rio Hurtado En Angostura De Pang ... 

    frac=0.9%
      [ 29/41] 5410002 Rio Aconcagua En Chacabuquito    ... 

    frac=6.5%
      [ 30/41] 5710001 Rio Maipo En El Manzano          ... 

    frac=13.8%
      [ 31/41] 5722002 Rio Mapocho En Los Almendros     ... 

    frac=3.7%
      [ 32/41] 6003001 Rio Cachapoal 5 Km. Aguas Abajo  ... 

    frac=6.8%
      [ 33/41] 6006001 Rio Pangal En Pangal             ... 

    frac=14.9%
      [ 34/41] 6013001 Rio Claro En Hacienda Las Nieves ... 

    frac=0.4%
      [ 35/41] 6028001 Rio Tinguiririca Bajo Los Brione ... 

    frac=6.0%
      [ 36/41] 7123001 Rio Mataquito En Licanten        ... 

    frac=0.4%
      [ 37/41] 7383001 Rio Maule En Forel               ... 

    frac=0.9%
      [ 38/41] 8141001 Rio Itata En Coelemu             ... 

    frac=0.8%
      [ 39/41] 8394001 Rio Biobio En Desembocadura      ... 

    frac=0.9%
      [ 40/41] 9140001 Rio Cautin En Almagro            ... 

    frac=1.3%
      [ 41/41] 9437002 Rio Tolten En Teodoro Schmidt    ... 

    frac=2.1%
      CR2MET: 41/41 OK
    
    ========== ERA5 (41 gauges) ==========
      [  1/41] 1001002 Rio Caquena En Vertedero         ... 

    frac=4.2%
      [  2/41] 10122003 Rio Calle Calle En Pupunahue     ... 

    frac=1.2%
      [  3/41] 1021002 Rio Guallatire En Guallatire     ... 

    frac=3.9%
      [  4/41] 10311001 Rio Bueno En Bueno               ... 

    frac=0.3%
      [  5/41] 10328001 Rio Pilmaiquen En San Pablo      ... 

    frac=0.0%
      [  6/41] 10364001 Rio Rahue En Forrahue            ... 

    frac=0.0%
      [  7/41] 10414001 Rio Maullin En Las Quemas        ... 

    frac=0.3%
      [  8/41] 10432002 Rio Chamiza Ante Junta Rio Chico ... 

    frac=1.9%
      [  9/41] 10523002 Rio Puelo En Carrera Basilio     ... 

    frac=4.6%
      [ 10/41] 10704002 Rio Futaleufu Ante Junta Rio Mal ... 

    frac=3.0%
      [ 11/41] 11040001 Rio Palena Bajo Junta Rosselot   ... 

    frac=5.3%
      [ 12/41] 11143001 Rio Cisnes Antes Junta Rio Moro  ... 

    frac=0.6%
      [ 13/41] 11143002 Rio Moro Antes Junta Rio Cisnes  ... 

    frac=0.5%
      [ 14/41] 11147002 Rio Grande En Carretera Austral  ... 

    frac=9.7%
      [ 15/41] 11342001 Rio Aysen En Puerto Aysen        ... 

    frac=3.4%
      [ 16/41] 11545000 Rio Baker Bajo ÑAdis             ... 

    frac=28.4%
      [ 17/41] 11711000 Rio Pascua Ante Junta Rio Quetru ... 

    frac=51.4%
      [ 18/41] 12289001 Rio Serrano En Desembocadura     ... 

    frac=42.9%
      [ 19/41] 12291001 Rio Prat En Desembocadura        ... 

    frac=0.2%
      [ 20/41] 12448001 Rio Grande En Isla Riesco        ... 

    frac=0.9%
      [ 21/41] 12452001 Rio Perez En Desembocadura       ... 

    frac=0.1%
      [ 22/41] 12582001 Rio San Juan En Desembocadura    ... 

    frac=0.2%

    
      [ 23/41] 2101001 Rio Loa Antes Represa Lequena    ... 

    frac=4.6%
      [ 24/41] 2103001 Rio San Pedro En Parshall N"1    ... 

    frac=0.6%
      [ 25/41] 3404001 Rio Jorquera En Vertedero        ... 

    frac=12.7%
      [ 26/41] 3820003 Rio Huasco En Santa Juana        ... 

    frac=25.3%
      [ 27/41] 4323001 Rio Elqui En Almendral           ... 

    frac=1.9%
      [ 28/41] 4503001 Rio Hurtado En Angostura De Pang ... 

    frac=1.5%
      [ 29/41] 5410002 Rio Aconcagua En Chacabuquito    ... 

    frac=7.7%
      [ 30/41] 5710001 Rio Maipo En El Manzano          ... 

    frac=15.9%
      [ 31/41] 5722002 Rio Mapocho En Los Almendros     ... 

    frac=4.9%
      [ 32/41] 6003001 Rio Cachapoal 5 Km. Aguas Abajo  ... 

    frac=6.7%
      [ 33/41] 6006001 Rio Pangal En Pangal             ... 

    frac=14.7%
      [ 34/41] 6013001 Rio Claro En Hacienda Las Nieves ... 

    frac=0.3%
      [ 35/41] 6028001 Rio Tinguiririca Bajo Los Brione ... 

    frac=5.7%
      [ 36/41] 7123001 Rio Mataquito En Licanten        ... 

    frac=0.3%
      [ 37/41] 7383001 Rio Maule En Forel               ... 

    frac=0.7%
      [ 38/41] 8141001 Rio Itata En Coelemu             ... 

    frac=0.6%
      [ 39/41] 8394001 Rio Biobio En Desembocadura      ... 

    frac=0.7%
      [ 40/41] 9140001 Rio Cautin En Almagro            ... 

    frac=1.0%
      [ 41/41] 9437002 Rio Tolten En Teodoro Schmidt    ... 

    frac=1.6%
      ERA5: 41/41 OK
    
    ========== CRU (41 gauges) ==========
      [  1/41] 1001002 Rio Caquena En Vertedero         ... 

    frac=1.4%
      [  2/41] 10122003 Rio Calle Calle En Pupunahue     ... 

    frac=0.8%
      [  3/41] 1021002 Rio Guallatire En Guallatire     ... 

    frac=1.7%
      [  4/41] 10311001 Rio Bueno En Bueno               ... 

    frac=0.2%
      [  5/41] 10328001 Rio Pilmaiquen En San Pablo      ... 

    frac=0.0%
      [  6/41] 10364001 Rio Rahue En Forrahue            ... 

    frac=0.0%
      [  7/41] 10414001 Rio Maullin En Las Quemas        ... 

    frac=0.2%
      [  8/41] 10432002 Rio Chamiza Ante Junta Rio Chico ... 

    frac=1.1%
      [  9/41] 10523002 Rio Puelo En Carrera Basilio     ... 

    frac=2.3%
      [ 10/41] 10704002 Rio Futaleufu Ante Junta Rio Mal ... 

    frac=1.5%
      [ 11/41] 11040001 Rio Palena Bajo Junta Rosselot   ... 

    frac=2.5%
      [ 12/41] 11143001 Rio Cisnes Antes Junta Rio Moro  ... 

    frac=0.3%
      [ 13/41] 11143002 Rio Moro Antes Junta Rio Cisnes  ... 

    frac=0.3%
      [ 14/41] 11147002 Rio Grande En Carretera Austral  ... 

    frac=3.9%
      [ 15/41] 11342001 Rio Aysen En Puerto Aysen        ... 

    frac=1.5%
      [ 16/41] 11545000 Rio Baker Bajo ÑAdis             ... 

    frac=12.1%
      [ 17/41] 11711000 Rio Pascua Ante Junta Rio Quetru ... 

    frac=23.1%
      [ 18/41] 12289001 Rio Serrano En Desembocadura     ... 

    frac=21.9%
      [ 19/41] 12291001 Rio Prat En Desembocadura        ... 

    frac=0.1%
      [ 20/41] 12448001 Rio Grande En Isla Riesco        ... 

    frac=0.9%
      [ 21/41] 12452001 Rio Perez En Desembocadura       ... 

    frac=0.1%
      [ 22/41] 12582001 Rio San Juan En Desembocadura    ... 

    frac=0.1%

    
      [ 23/41] 2101001 Rio Loa Antes Represa Lequena    ... 

    frac=1.1%
      [ 24/41] 2103001 Rio San Pedro En Parshall N"1    ... 

    frac=0.2%
      [ 25/41] 3404001 Rio Jorquera En Vertedero        ... 

    frac=9.1%

    
      [ 26/41] 3820003 Rio Huasco En Santa Juana        ... 

    frac=18.7%
      [ 27/41] 4323001 Rio Elqui En Almendral           ... 

    frac=1.7%
      [ 28/41] 4503001 Rio Hurtado En Angostura De Pang ... 

    frac=0.9%
      [ 29/41] 5410002 Rio Aconcagua En Chacabuquito    ... 

    frac=5.7%
      [ 30/41] 5710001 Rio Maipo En El Manzano          ... 

    frac=10.1%
      [ 31/41] 5722002 Rio Mapocho En Los Almendros     ... 

    frac=3.2%
      [ 32/41] 6003001 Rio Cachapoal 5 Km. Aguas Abajo  ... 

    frac=4.0%
      [ 33/41] 6006001 Rio Pangal En Pangal             ... 

    frac=8.3%
      [ 34/41] 6013001 Rio Claro En Hacienda Las Nieves ... 

    frac=0.2%
      [ 35/41] 6028001 Rio Tinguiririca Bajo Los Brione ... 

    frac=3.7%
      [ 36/41] 7123001 Rio Mataquito En Licanten        ... 

    frac=0.2%
      [ 37/41] 7383001 Rio Maule En Forel               ... 

    frac=0.4%
      [ 38/41] 8141001 Rio Itata En Coelemu             ... 

    frac=0.4%
      [ 39/41] 8394001 Rio Biobio En Desembocadura      ... 

    frac=0.6%
      [ 40/41] 9140001 Rio Cautin En Almagro            ... 

    frac=0.8%
      [ 41/41] 9437002 Rio Tolten En Teodoro Schmidt    ... 

    frac=1.3%
      CRU: 41/41 OK
    
    All datasets complete
    RESULTS saved to /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/RESULTS.pkl


    
    0 gauges with mean annual fraction > 100% (complete years only, flagged not excluded)
    
    Markdown report saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/QC_high_frac_gauges_for_Alexis.md


    RESULTS saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/RESULTS.pkl


    Gauges excluded (mean annual fraction > 100%): 0
    
    None (notebook 02 automatic exclusion already removed them)
    
    Remaining gauges in RESULTS/GAUGE_INFO_FRAC: 41
    All downstream cells will automatically use the clean set.
    To use the sub-basins of an excluded basin instead, add its ID to EXTRA_EXCLUDE in 02_final_basin_set.ipynb and rerun 02 and this notebook.
    Markdown report saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/QC_excluded_high_frac_for_Alexis.md


    Number of basins where glacier runoff > streamflow in more than X% of months with data:
            >5%  >10%  >20%  >30%
    CR2MET    1     0     0     0
    ERA5      3     1     0     0
    CRU       2     0     0     0
    
    Worst basins (sorted by CR2MET). Values = % of months with data where modeled glacier runoff > measured streamflow, per climate dataset:
                                      gauge_name  CR2MET  ERA5  CRU
    3404001            Rio Jorquera En Vertedero     5.3   6.8  5.8
    3820003            Rio Huasco En Santa Juana     4.5   7.2  5.4
    11545000                Rio Baker Bajo ÑAdis     1.1   1.7  1.1
    11711000    Rio Pascua Ante Junta Rio Quetru     1.1  15.7  1.1
    8141001                 Rio Itata En Coelemu     0.9   0.9  0.0
    9140001                Rio Cautin En Almagro     0.9   0.9  0.0
    6006001                 Rio Pangal En Pangal     0.4   1.3  0.0
    1001002             Rio Caquena En Vertedero     0.0   0.0  0.0
    5710001              Rio Maipo En El Manzano     0.0   1.8  0.0
    4323001               Rio Elqui En Almendral     0.0   0.0  0.0
    4503001   Rio Hurtado En Angostura De Pangue     0.0   0.9  0.0
    5410002        Rio Aconcagua En Chacabuquito     0.0   0.0  0.0


    Saved 41 basins
    
    Mask candidates (rare, extreme, all datasets):
                        gauge_name  CR2MET  ERA5  CRU  CR2MET_max_ratio  ERA5_max_ratio  CRU_max_ratio
    11545000  Rio Baker Bajo ÑAdis     1.1   1.7  1.1             415.6           571.1          293.1


    11545000 Rio Baker Bajo ÑAdis: masked 1 months [(2017, 1)]
    11711000 Rio Pascua Ante Junta Rio Quetru: masked 1 months [(2016, 3)]
    
    2 basins with masked months (ratio > 20x in all datasets)


    Saved /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/RESULTS_final.pkl (41 basins per dataset)


    Computing national melt totals (all simulated glaciers)...
      CR2MET: all glaciers = 80.79 km3/yr (13,038 with melt) | final basins = 23.04 km3/yr
      ERA5: all glaciers = 102.53 km3/yr (13,057 with melt) | final basins = 29.67 km3/yr


      CRU: all glaciers = 48.02 km3/yr (13,014 with melt) | final basins = 14.09 km3/yr
    
    National totals saved
          CR2MET_km3  ERA5_km3  CRU_km3
    year                               
    2000      67.718    77.033   43.002
    2001      72.380    75.367   42.979
    2002      71.584    76.947   47.275
    2003      80.569    93.747   48.384
    2004      92.170   127.288   53.411
    2005      79.366   104.143   49.349
    2006      82.050   101.102   51.555
    2007      72.476    91.071   42.318
    2008      87.774   123.160   48.661
    2009      81.281    99.245   48.526
    2010      76.010    92.685   44.746
    2011      87.076   105.259   49.463
    2012      79.179   107.144   51.279
    2013      86.986   122.568   49.118
    2014      75.753   100.026   45.044
    2015      81.590   109.369   47.429
    2016      83.044   117.871   48.590
    2017      89.487   116.417   53.080
    2018      85.009   107.484   47.950
    2019      84.276   102.715   48.195


    CR2MET: 41 basins (0 high-frac flagged)


    ERA5: 41 basins (0 high-frac flagged)


    CRU: 41 basins (0 high-frac flagged)
    Combined: 123 rows saved


    CR2MET: 41 monthly CSVs saved


    ERA5: 41 monthly CSVs saved
    CRU: 41 monthly CSVs saved


    === Dataset sensitivity: glacier runoff fraction ===
    (excluding 0 high-frac gauges)
    
    CR2MET vs ERA5 (n=41):
      Mean diff (ERA5-CR2MET): +1.31 pp
      RMSD:                  3.68 pp
      Pearson r:             0.991  (p=4.677e-36)
      Wilcoxon p:            6.344e-02
    
    CR2MET vs CRU (n=41):
      Mean diff (CRU-CR2MET): -1.71 pp
      RMSD:                  3.29 pp
      Pearson r:             0.970  (p=1.094e-25)
      Wilcoxon p:            4.108e-08
    
    ERA5 vs CRU (n=41):
      Mean diff (CRU-ERA5): -3.02 pp
      RMSD:                  6.50 pp
      Pearson r:             0.975  (p=3.457e-27)
      Wilcoxon p:            6.366e-12
    
    Mean annual fraction by cluster and dataset:
    dataset          CR2MET   CRU   ERA5
    primary_cluster                     
    OT3                2.71  1.56   4.05
    DA1                5.62  5.27   7.75
    DA2                8.02  6.34   9.54
    DA3                5.67  3.27   5.53
    WA1                1.23  0.69   0.94
    WA2                2.39  1.15   2.46
    WA4               14.53  8.86  20.03
    WA6               10.23  7.66  14.64



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_26_0.png)
    



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_27_0.png)
    


    Computing fractions...


    Done
    Colour scale: 0 – 46.2%
    Pre-joining bounds...
    Pre-joined: 41 basins, 6 panels



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_28_2.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/map_glacier_fraction_chile_CR2MET.png



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_29_0.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/map_glacier_fraction_piecharts_CR2MET.png


    WA1 gauges: 7
      7123001  Rio Mataquito En Licanten                 lat=-35.26
      7383001  Rio Maule En Forel                        lat=-36.01
      8141001  Rio Itata En Coelemu                      lat=-36.82
      8394001  Rio Biobio En Desembocadura               lat=-37.85
      9140001  Rio Cautin En Almagro                     lat=-38.61
      9437002  Rio Tolten En Teodoro Schmidt             lat=-38.96
      10122003  Rio Calle Calle En Pupunahue              lat=-39.74



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_30_1.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/map_glacier_fraction_WA1_zoom_CR2MET.png



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_31_0.png)
    


###looking at high frac basin: 

    CR2MET flagged: []
    ERA5 flagged: []
    CRU flagged: []
              CR2MET  ERA5   CRU
    gauge_id                    
    11711000    34.7  51.4  23.1



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_34_0.png)
    



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_35_0.png)
    



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_36_0.png)
    



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_37_0.png)
    


    ======================================================================
    SUMMARY STATISTICS — All-Chile Glacier Runoff Analysis
    ======================================================================
    
    Spatial coverage:
      Total RGI glaciers:                    13246
      Glaciers in the final basins:           6286
      Final basins:                             41
      Gauges passing Q completeness filter:     41
      Gauges with high-frac flag (>100%):        0  (flagged, not excluded)
    
    National glacier runoff (all simulated glaciers, 2000-2019 mean):
      CR2MET  : 80.79 +/- 6.56 km3/yr
      ERA5    : 102.53 +/- 15.11 km3/yr
      CRU     : 48.02 +/- 3.14 km3/yr
    
    Mean annual glacier fraction (non-flagged gauges only):
      CR2MET  : mean=5.28%  median=2.14%  max=34.7%
      ERA5    : mean=6.59%  median=1.86%  max=51.4%
      CRU     : mean=3.57%  median=1.14%  max=23.1%
    
    Allipen (9402001) — CR2MET:
    
    Outputs saved to: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins


    Table saved: 41 basins
    
    gauge_id                                       gauge_name    lat primary_cluster  basin_area_km2  glacier_area_km2  glacier_area_pct_of_basin  q_annual_m3s  q_DJF_m3s  q_Feb_m3s  frac_annual_CR2MET  frac_annual_ERA5  frac_annual_CRU  frac_DJF_CR2MET  frac_DJF_ERA5  frac_DJF_CRU  frac_Feb_CR2MET  frac_Feb_ERA5  frac_Feb_CRU
     1001002                         Rio Caquena En Vertedero -18.08             OT3          467.56              1.21                       0.26          1.07       1.37       1.90                3.05              4.17             1.43             9.09           4.28          3.75            15.25           2.13          4.67
     1021002                     Rio Guallatire En Guallatire -18.43             OT3           49.70              0.64                       1.29          0.37       0.37       0.38                2.38              3.93             1.68             7.57           8.70          4.94            11.45           2.39          6.13
     2101001                    Rio Loa Antes Represa Lequena -21.22             DA1            2053              0.63                       0.03          0.59       0.74       1.13                3.65              4.60             1.09             9.10          11.96          3.15            13.35           6.34          3.42
     2103001                    Rio San Pedro En Parshall N"1 -21.89             DA1            1157              0.32                       0.03          1.21       1.18       1.17                0.45              0.55             0.17             1.30           1.66          0.57             2.75           0.64          0.73
     3404001                        Rio Jorquera En Vertedero -27.91             DA1            4198              3.18                       0.08          0.59       0.42       0.37                9.34             12.69             9.08            61.30          87.09         60.31            89.17          82.26        103.38
     3820003                        Rio Huasco En Santa Juana -29.08             DA1            7384             33.12                       0.45          4.76       6.39       6.20               18.24             25.33            18.67            51.83          85.79         57.22            56.17          91.26         74.30
     4323001                           Rio Elqui En Almendral -30.09             DA1            6609              4.07                       0.06          8.37      10.79       9.71                1.15              1.86             1.72             3.68           6.38          5.52             3.16           6.61          5.45
     4503001               Rio Hurtado En Angostura De Pangue -30.49             DA1            1837              0.51                       0.03          3.02       2.28       1.48                0.91              1.46             0.88             8.41          16.05          8.31            10.05          20.49          8.41
     5410002                    Rio Aconcagua En Chacabuquito -32.96             DA2            2113             50.40                       2.38         29.50      53.21      34.22                6.51              7.74             5.69            11.40          16.00         10.30            20.84          32.11         15.26
     5722002                     Rio Mapocho En Los Almendros -33.21             DA2          637.96              4.45                       0.70          5.17       5.41       3.39                3.74              4.92             3.22             9.55          15.41          9.91            18.28          29.88         13.00
     5710001                          Rio Maipo En El Manzano -33.74             DA2            4839            350.65                       7.25        104.43     173.38     138.10               13.80             15.95            10.10            23.22          33.58         18.76            36.26          58.34         23.60
     6006001                             Rio Pangal En Pangal -34.17             DA3          519.91             32.39                       6.23         14.01      26.22      17.65               14.87             14.72             8.25            18.79          26.06         10.98            33.28          56.64         18.23
     6003001 Rio Cachapoal 5 Km. Aguas Abajo Junta Cortaderal -34.47             DA3          964.69             47.96                       4.97         42.66      77.57      58.46                6.76              6.66             4.01             8.46          11.36          4.50            13.02          20.12          6.46
     6013001                 Rio Claro En Hacienda Las Nieves -34.57             DA3          244.97              0.29                       0.12          7.13       8.46       5.49                0.35              0.26             0.20             0.69           0.71          0.36             1.27           1.36          0.62
     6028001                Rio Tinguiririca Bajo Los Briones -34.78             DA3            1438             37.54                       2.61         47.99      79.34      60.48                5.97              5.68             3.68             8.87          11.98          5.93            14.72          23.32          8.43
     7123001                        Rio Mataquito En Licanten -35.26             DA3            5700              4.04                       0.07        112.41      61.66      27.13                0.41              0.34             0.23             3.32           3.57          1.74            12.57          13.93          5.94
     7383001                               Rio Maule En Forel -36.01             WA1           20515             50.82                       0.25        511.77     224.22     147.34                0.86              0.69             0.40             3.55           4.54          1.83             6.04           7.56          3.01
     8141001                             Rio Itata En Coelemu -36.82             WA1           10405             23.84                       0.23        319.86      70.27      33.06                0.78              0.55             0.35             8.38           8.42          3.69            21.42          20.94          8.72
     8394001                      Rio Biobio En Desembocadura -37.85             WA1           24270             74.31                       0.31        937.78     402.71     283.81                0.88              0.65             0.56             4.78           4.38          2.62             8.56           7.85          4.39
     9140001                            Rio Cautin En Almagro -38.61             WA1            5547             28.78                       0.52        259.15      78.86      52.61                1.30              0.96             0.78            15.42          13.30          7.55            38.29          34.37         16.97
     9437002                    Rio Tolten En Teodoro Schmidt -38.96             WA1            7927             83.40                       1.05        524.81     288.43     218.14                2.14              1.61             1.26             8.51           7.45          4.48            13.07          11.21          6.32
    10122003                     Rio Calle Calle En Pupunahue -39.74             WA1            6495             46.04                       0.71        450.21     236.68     164.85                1.42              1.18             0.77             4.22           5.46          2.96             7.11           9.34          4.89
    10311001                               Rio Bueno En Bueno -40.20             WA2            4158              8.96                       0.22        354.06     267.37     201.46                0.39              0.27             0.20             0.85           0.96          0.63             1.25           1.46          0.92
    10328001                      Rio Pilmaiquen En San Pablo -40.58             WA2            2473              0.09                       0.00        162.06     104.27      76.23                0.01              0.01             0.01             0.04           0.04          0.03             0.07           0.06          0.04
    10364001                            Rio Rahue En Forrahue -41.01             WA2            5603              0.56                       0.01        246.53     126.83      94.07                0.03              0.03             0.02             0.10           0.13          0.08             0.16           0.21          0.13
    10414001                        Rio Maullin En Las Quemas -41.14             WA2            2278              2.25                       0.10         87.39      72.71      64.07                0.30              0.27             0.18             0.80           0.94          0.71             1.10           1.37          0.93
    10432002                 Rio Chamiza Ante Junta Rio Chico -41.38             WA2          588.89              1.78                       0.30         10.73       5.39       3.80                2.14              1.94             1.14             7.46           9.52          6.44            12.58          16.84         11.19
    10523002                     Rio Puelo En Carrera Basilio -42.08             WA2            8856            229.09                       2.59        635.03     539.42     359.38                5.03              4.60             2.31            11.47          14.79          5.79            19.49          26.39          9.79
    10704002              Rio Futaleufu Ante Junta Rio Malito -42.83             WA2            8688            128.56                       1.48        463.50     422.43     323.99                3.29              3.03             1.53             8.08           9.33          3.66            12.70          14.62          5.31
    11040001                   Rio Palena Bajo Junta Rosselot -43.90             WA2           12433            325.42                       2.62        810.20     770.01     509.74                5.22              5.31             2.48            11.09          13.91          5.05            19.05          24.87          8.54
    11143001                  Rio Cisnes Antes Junta Rio Moro -44.50             WA2            2258              2.83                       0.13         44.19      28.77      12.64                0.50              0.59             0.28             2.11           2.87          1.03             6.48           9.45          2.96
    11147002                  Rio Grande En Carretera Austral -44.57             WA2          127.69             17.70                      13.86         19.87      23.88      19.24                8.46              9.66             3.95            14.34          21.33          6.55            19.63          31.24          8.48
    11143002                  Rio Moro Antes Junta Rio Cisnes -44.73             WA2          133.90              0.30                       0.23          4.10       2.24       1.00                0.48              0.47             0.31             3.27           2.91          1.51             8.81           7.73          3.60
    11342001                        Rio Aysen En Puerto Aysen -45.68             WA2           11431            146.02                       1.28        531.23     456.31     343.31                2.88              3.40             1.46             8.83          10.76          3.49            14.19          17.57          5.24
    11545000                             Rio Baker Bajo ÑAdis -46.77             WA4           27403              1876                       6.85        978.03       1251       1324               23.21             28.44            12.13            37.58          51.59         18.13            40.11          65.37         19.73
    11711000                 Rio Pascua Ante Junta Rio Quetru -48.44             WA4           14121              2378                      16.84        707.60     829.97       1011               34.66             51.36            23.06            64.06         112.45         38.04            54.18         117.54         35.38
    12289001                     Rio Serrano En Desembocadura -51.04             WA6            8575            937.71                      10.94        436.16     747.98     854.67               29.78             42.87            21.94            34.63          53.77         21.96            33.08          60.38         22.70
    12291001                        Rio Prat En Desembocadura -51.47             WA4          219.98              0.06                       0.03          2.69       2.44       1.85                0.13              0.18             0.12             0.41           0.63          0.34             0.58           1.12          0.51
    12452001                       Rio Perez En Desembocadura -52.32             WA4          308.23              0.24                       0.08          8.49       8.61       6.37                0.12              0.14             0.14             0.33           0.37          0.27             0.58           0.62          0.47
    12448001                        Rio Grande En Isla Riesco -52.95             WA6          604.14              2.60                       0.43         20.86      14.24      10.59                0.80              0.90             0.93             3.36           3.45          2.67             6.70           6.42          5.25
    12582001                    Rio San Juan En Desembocadura -53.58             WA6          864.01              0.58                       0.07         20.22       8.83       6.77                0.11              0.16             0.11             0.60           0.79          0.39             0.97           1.14          0.63



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_40_0.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/feb_timeseries_trends_araucania.png


## looking at the high frac flag basins: 

    Plotting 0 high-frac flagged gauges...



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_43_0.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/bubble_heatmap_anomaly_abssize_araucania_CR2MET.png



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_44_0.png)
    


    Saved: /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/map_glacier_fraction_megadrought_CR2MET.png


    Glacier runoff as % of streamflow: CR2MET (range across CR2MET, ERA5, CRU), complete years only
    Seasonal values = mean over complete years of (glacier runoff / streamflow) in those months
    
    Santiago                 5710001   Rio Maipo En El Manzano                FINAL glaciers= 259 (350.7 km2, 7.25% of basin)  complete yrs=18
                                       annual 13.8 (10.1-15.9) | DJF 23.2 (18.8-33.6) | Feb 36.3 (23.6-58.3) | Mar 31.3 (22.6-35.0)
                                       2000-09 10.5 (7.3-13.0) -> 2010-19 17.9 (13.5-19.6) | months glacier>Q: 0%, 2%, 0%
    
    Santiago                 5722002   Rio Mapocho En Los Almendros           FINAL glaciers=  11 (4.5 km2, 0.70% of basin)  complete yrs=18
                                       annual 3.7 (3.2-4.9) | DJF 9.5 (9.5-15.4) | Feb 18.3 (13.0-29.9) | Mar 15.6 (9.4-15.6)
                                       2000-09 2.4 (1.8-3.0) -> 2010-19 5.5 (4.9-7.3) | months glacier>Q: 0%, 0%, 0%
    
    Santiago                 5721001   Estero Yerba Loca Antes Junta San Fran       glaciers=   8 (2.3 km2, 2.09% of basin)  complete yrs=18
                                       annual 10.3 (8.8-12.9) | DJF 14.2 (14.2-22.9) | Feb 24.8 (17.4-43.4) | Mar 27.6 (20.1-27.6)
                                       2000-09 7.9 (6.6-9.7) -> 2010-19 13.3 (11.5-16.8) | months glacier>Q: 0%, 0%, 0%
    
    Concepción / Los Ángeles 8394001   Rio Biobio En Desembocadura            FINAL glaciers= 130 (74.3 km2, 0.31% of basin)  complete yrs=12
                                       annual 0.9 (0.6-0.9) | DJF 4.8 (2.6-4.8) | Feb 8.6 (4.4-8.6) | Mar 4.8 (2.7-4.8)
                                       2000-09 0.7 (0.4-0.7) -> 2010-19 1.3 (0.8-1.3) | months glacier>Q: 0%, 0%, 0%
    
    Chillán                  8117005   Rio Chillan En Camino A Confluencia          glaciers=   3 (2.5 km2, 0.32% of basin)  complete yrs=14
                                       annual 1.6 (0.8-1.6) | DJF 29.6 (14.0-29.6) | Feb 65.6 (27.8-65.6) | Mar 47.1 (19.5-47.1)
                                       2000-09 1.3 (0.6-1.3) -> 2010-19 2.2 (1.1-2.2) | months glacier>Q: 3%, 3%, 0%
    
    Chillán                  8141001   Rio Itata En Coelemu                   FINAL glaciers=  62 (23.8 km2, 0.23% of basin)  complete yrs=12
                                       annual 0.8 (0.4-0.8) | DJF 8.4 (3.7-8.4) | Feb 21.4 (8.7-21.4) | Mar 14.1 (5.7-14.1)
                                       2000-09 0.7 (0.3-0.7) -> 2010-19 0.9 (0.4-0.9) | months glacier>Q: 1%, 1%, 0%
    
    Temuco                   9129002   Rio Cautin En Cajon                          glaciers=  43 (15.5 km2, 0.56% of basin)  complete yrs=19
                                       annual 1.5 (0.9-1.5) | DJF 8.7 (4.1-8.7) | Feb 15.6 (6.8-15.6) | Mar 11.0 (5.4-11.0)
                                       2000-09 1.3 (0.8-1.3) -> 2010-19 1.7 (0.9-1.7) | months glacier>Q: 0%, 0%, 0%
    
    Temuco                   9140001   Rio Cautin En Almagro                  FINAL glaciers=  67 (28.8 km2, 0.52% of basin)  complete yrs=11
                                       annual 1.3 (0.8-1.3) | DJF 15.4 (7.6-15.4) | Feb 38.3 (17.0-38.3) | Mar 17.5 (8.6-17.5)
                                       2000-09 1.3 (0.8-1.3) -> 2010-19 1.3 (0.8-1.3) | months glacier>Q: 1%, 1%, 0%
    
    Valdivia                 10122003  Rio Calle Calle En Pupunahue           FINAL glaciers=  36 (46.0 km2, 0.71% of basin)  complete yrs=12
                                       annual 1.4 (0.8-1.4) | DJF 4.2 (3.0-5.5) | Feb 7.1 (4.9-9.3) | Mar 6.9 (4.2-7.7)
                                       2000-09 1.3 (0.7-1.3) -> 2010-19 1.5 (0.8-1.5) | months glacier>Q: 0%, 0%, 0%
    
    Valdivia                 10122001  Rio Calle Calle En Balsa San Javier          glaciers=  36 (46.0 km2, 0.70% of basin)  complete yrs=6
                                       annual 1.4 (0.7-1.4) | DJF 4.3 (3.1-5.6) | Feb 8.7 (6.0-12.1) | Mar 7.4 (4.6-7.5)
                                       2000-09 1.4 (0.7-1.4) -> 2010-19 n/a | months glacier>Q: 0%, 0%, 0%
                                       NOTE: fails completeness: indicative only
    
    Puerto Montt             10414001  Rio Maullin En Las Quemas              FINAL glaciers=   6 (2.2 km2, 0.10% of basin)  complete yrs=17
                                       annual 0.3 (0.2-0.3) | DJF 0.8 (0.7-0.9) | Feb 1.1 (0.9-1.4) | Mar 0.9 (0.4-0.9)
                                       2000-09 0.3 (0.2-0.3) -> 2010-19 0.3 (0.2-0.3) | months glacier>Q: 0%, 0%, 0%
    
    Puerto Montt             10432002  Rio Chamiza Ante Junta Rio Chico       FINAL glaciers=   3 (1.8 km2, 0.30% of basin)  complete yrs=12
                                       annual 2.1 (1.1-2.1) | DJF 7.5 (6.4-9.5) | Feb 12.6 (11.2-16.8) | Mar 8.2 (5.4-9.7)
                                       2000-09 2.0 (1.1-2.0) -> 2010-19 2.2 (1.2-2.2) | months glacier>Q: 0%, 0%, 0%
    



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_46_0.png)
    


    28 RGI glaciers within 8 km, 17.47 km² (Spencer et al.: 16.02 km² in 1975, 2.91 in 2000, 1.90 in 2019)
    RGI outline dates: {'20009999': 28}
    CR2MET/WA1 mb.csv year columns: ['0', '1'] ... ['19']  (assumed 2000-2019)
    CR2MET: OGGM output for 28 of 28 glaciers
    ERA5: OGGM output for 28 of 28 glaciers
    CRU: OGGM output for 28 of 28 glaciers
    
                                         specific MB (m w.e./yr)   total mass change (10^6 m3 w.e./yr)   area (km2)
      Hugonnet et al. 2021, 2000-2019    -0.33 ± 0.15            -5.78                              17.47 (RGI)
      OGGM CR2MET 2000-2019            -0.33  (calibrated to Hugonnet)
      OGGM ERA5   2000-2019            -0.33  (calibrated to Hugonnet)
      OGGM CRU    2000-2019            -0.33  (calibrated to Hugonnet)
      Spencer et al. 2026, 1954-2000           -0.42 ± 0.20              n/a (fill mean area)
      Spencer et al. 2026, 2000-2018 ASTER     -0.61 ± 0.06            -1.47                              2.41
          OGGM same years: CR2MET -0.28, ERA5 -0.29, CRU -0.31
      Spencer et al. 2026, 2000-2025 Pléiades  -0.60 ± 0.38              n/a (fill mean area)
          OGGM same years: CR2MET -0.33, ERA5 -0.33, CRU -0.33
    
    Per glacier, 2000-2019 (m w.e./yr):
                    area_km2  Hugonnet  Hug_err  OGGM_CR2MET  OGGM_ERA5  OGGM_CRU
    RGI60-17.13013      2.43     -0.24     0.13        -0.24      -0.24     -0.24
    RGI60-17.13052      2.18     -0.26     0.13        -0.26      -0.26     -0.26
    RGI60-17.13024      1.62     -0.15     0.14        -0.15      -0.15     -0.15
    RGI60-17.13050      1.46     -0.74     0.18        -0.74      -0.74     -0.74
    RGI60-17.13045      1.26     -0.78     0.16        -0.78      -0.78     -0.78
    RGI60-17.13034      1.04     -0.20     0.14        -0.20      -0.20     -0.20
    RGI60-17.13000      0.95     -0.12     0.14        -0.12      -0.12     -0.12
    RGI60-17.13031      0.87     -0.13     0.14        -0.13      -0.13     -0.13
    RGI60-17.13020      0.83     -0.46     0.16        -0.46      -0.46     -0.46
    RGI60-17.13056      0.74     -0.23     0.16        -0.23      -0.23     -0.23
    RGI60-17.13047      0.72     -0.43     0.17        -0.43      -0.43     -0.43
    RGI60-17.13051      0.54     -0.14     0.15        -0.14      -0.14     -0.14
    RGI60-17.13058      0.52     -0.16     0.15        -0.16      -0.16     -0.16
    RGI60-17.13044      0.35     -0.79     0.22        -0.79      -0.79     -0.79
    RGI60-17.13021      0.32     -0.57     0.21        -0.57      -0.57     -0.57
    RGI60-17.13022      0.26     -0.37     0.19        -0.37      -0.37     -0.37
    RGI60-17.13030      0.24     -0.12     0.18        -0.12      -0.12     -0.12
    RGI60-17.13049      0.20     -0.22     0.20        -0.22      -0.22     -0.22
    RGI60-17.13033      0.18     -0.46     0.18        -0.46      -0.46     -0.46
    RGI60-17.13009      0.17     -0.07     0.16        -0.07      -0.07     -0.07
    RGI60-17.13026      0.16     -0.43     0.21        -0.43      -0.43     -0.43
    RGI60-17.13054      0.15     -0.22     0.20        -0.22      -0.22     -0.22
    RGI60-17.13014      0.07     -0.45     0.23        -0.45      -0.45     -0.45
    RGI60-17.13011      0.06     -0.16     0.22        -0.16      -0.16     -0.16
    RGI60-17.12998      0.06     -0.06     0.17        -0.06      -0.06     -0.06
    RGI60-17.13029      0.04     -0.09     0.21        -0.09      -0.09     -0.09
    RGI60-17.13018      0.04     -0.07     0.18        -0.07      -0.07     -0.07
    RGI60-17.13008      0.01     -0.22     0.32        -0.22      -0.22     -0.22



    
![png](03_glacier_streamflow_fraction_files/03_glacier_streamflow_fraction_47_1.png)
    


    3 RGI glaciers in 8117005, RGI area 2.52 km2 | area used for your MB: 0.35 km2 (scaled by whole-complex ratio)
                     Area Cluster  CenLat  CenLon
    RGIId                                        
    RGI60-17.13045  1.256     WA1 -36.836 -71.415
    RGI60-17.13047  0.722     WA1 -36.828 -71.419
    RGI60-17.13051  0.540     WA1 -36.816 -71.441 
    
    Years used (complete, 12 months of Q): 13


    
    Glacier contribution to Río Chillán streamflow (% of Q), complete years:
                                                    estimate  source  annual   DJF   Feb   Mar  mean_water_1e6m3_yr
        LOWER: net ice loss, Spencer et al. MB x mapped area Spencer    0.04  0.78  1.98  1.05                 0.21
           MIDDLE: net ice loss, Hugonnet/OGGM MB x RGI area  CR2MET    0.24  2.63  7.27  4.04                 0.67
           MIDDLE: net ice loss, Hugonnet/OGGM MB x RGI area    ERA5    0.22  3.40 10.12  5.18                 0.85
           MIDDLE: net ice loss, Hugonnet/OGGM MB x RGI area     CRU    0.24  4.18 10.42  5.69                 1.14
    UPPER: OGGM total glacier runoff (melt + rain), RGI area  CR2MET    1.53 26.30 70.70 47.18                 8.64
    UPPER: OGGM total glacier runoff (melt + rain), RGI area    ERA5    1.05 24.81 64.26 28.24                 5.92
    UPPER: OGGM total glacier runoff (melt + rain), RGI area     CRU    0.75 12.54 29.80 19.14                 4.24
    
    Summary (middle and upper = mean of CR2MET, ERA5, CRU):
                          annual   DJF   Feb   Mar
    lower (Spencer MB)       0.0   0.8   2.0   1.1
    middle (Hugonnet MB)     0.2   3.4   9.3   5.0
    upper (OGGM runoff)      1.1  21.2  54.9  31.5


    Complete years used: 2000-09: 9 ([2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2009]) | 2010-19: 4 ([2011, 2012, 2013, 2015])
    
    Glacier contribution to Río Chillán streamflow (% of Q), by period and dataset:
     bound  source  period  annual   DJF   Feb   Mar  glacier_water_1e6m3_yr  Q_1e6m3_yr
     LOWER Spencer 2000-09    0.03  0.77  2.11  1.06                    0.21      771.02
     LOWER Spencer 2010-19    0.05  0.79  1.66  1.03                    0.21      447.25
    MIDDLE  CR2MET 2000-09    0.10  0.46  3.66  1.23                    0.00      771.02
    MIDDLE  CR2MET 2010-19    0.54  7.51 15.39 10.36                    2.18      447.25
    MIDDLE    ERA5 2000-09    0.11  1.66  7.81  3.19                    0.33      771.02
    MIDDLE    ERA5 2010-19    0.47  7.32 15.32  9.65                    2.00      447.25
    MIDDLE     CRU 2000-09    0.17  3.33  9.43  4.58                    0.89      771.02
    MIDDLE     CRU 2010-19    0.41  6.10 12.67  8.20                    1.71      447.25
     UPPER  CR2MET 2000-09    1.29 26.02 76.69 48.28                    8.58      771.02
     UPPER  CR2MET 2010-19    2.08 26.92 57.21 44.71                    8.77      447.25
     UPPER    ERA5 2000-09    0.86 23.78 69.10 28.99                    5.74      771.02
     UPPER    ERA5 2010-19    1.48 27.13 53.38 26.55                    6.34      447.25
     UPPER     CRU 2000-09    0.63 12.36 31.83 19.43                    4.24      771.02
     UPPER     CRU 2010-19    1.00 12.94 25.24 18.49                    4.23      447.25
    
    Summary (middle and upper = mean of CR2MET, ERA5, CRU):
                    annual    DJF    Feb    Mar  glacier_water_1e6m3_yr  Q_1e6m3_yr
    bound  period                                                                  
    LOWER  2000-09    0.03   0.77   2.11   1.06                    0.21      771.02
           2010-19    0.05   0.79   1.66   1.03                    0.21      447.25
    MIDDLE 2000-09    0.13   1.82   6.97   3.00                    0.41      771.02
           2010-19    0.47   6.98  14.46   9.40                    1.96      447.25
    UPPER  2000-09    0.93  20.72  59.21  32.23                    6.19      771.02
           2010-19    1.52  22.33  45.28  29.92                    6.45      447.25
    
    Change, megadrought minus 2000-09 (percentage points; water and Q in 10^6 m3/yr):
            annual   DJF    Feb   Mar  glacier_water_1e6m3_yr  Q_1e6m3_yr
    bound                                                                
    LOWER     0.02  0.01  -0.45 -0.03                    0.00     -323.77
    MIDDLE    0.35  5.16   7.49  6.40                    1.55     -323.77
    UPPER     0.59  1.61 -13.93 -2.32                    0.26     -323.77


    calendar_month_2d: [ 1  2  3  4  5  6  7  8  9 10 11 12] -> month index 0 is JANUARY (calendar order, OK)
    
    CR2MET: melt on the 3 Río Chillán glaciers, mean by month (water years 2000-2018)
         melt_1e3m3  rain_1e3m3  pct_from_seasonal_snow  pct_from_ice_firn
    Oct        73.5       117.5                   100.0                0.0
    Nov       432.0       209.7                   100.0                0.0
    Dec      1147.7       194.6                   100.0                0.0
    Jan      1550.0       122.9                    95.6                4.4
    Feb      1618.5       186.5                    82.1               17.9
    Mar      1278.0       192.6                    41.9               58.1
    Apr       592.9       367.2                     8.4               91.6
    
    ERA5: melt on the 3 Río Chillán glaciers, mean by month (water years 2000-2018)
         melt_1e3m3  rain_1e3m3  pct_from_seasonal_snow  pct_from_ice_firn
    Oct        17.7        16.8                   100.0                0.0
    Nov       261.7        65.3                   100.0                0.0
    Dec      1068.5       107.1                   100.0                0.0
    Jan      1693.2        81.7                    94.0                6.0
    Feb      1476.9       141.9                    55.1               44.9
    Mar       779.0        69.9                    32.7               67.3
    Apr        80.0        47.3                    61.4               38.6
    
    CRU: melt on the 3 Río Chillán glaciers, mean by month (water years 2000-2018)
         melt_1e3m3  rain_1e3m3  pct_from_seasonal_snow  pct_from_ice_firn
    Oct       149.6        81.6                   100.0                0.0
    Nov       386.5        98.8                   100.0                0.0
    Dec       639.3        56.4                   100.0                0.0
    Jan       767.5        43.2                    78.1               21.9
    Feb       685.2        90.1                    32.1               67.9
    Mar       499.3       111.1                    10.2               89.8
    Apr       172.7       140.1                    27.4               72.6

