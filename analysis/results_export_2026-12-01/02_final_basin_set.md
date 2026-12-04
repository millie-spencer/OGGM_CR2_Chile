# 02. Final basin set: glaciers inside CAMELS-CL gauged basins

Builds, checks and saves the basin set used for all glacier-streamflow analysis (strategy C).

**How the basins are chosen**
1. Start from the CAMELS-CL basins that contain at least one RGI glacier.
2. Keep the largest basins, meaning those not contained in any other basin.
3. If the gauge of a largest basin fails the streamflow checks, use the basins nested directly inside it instead, and go one level further in where those also fail.
4. A glacier outside all usable basins is left out. Every glacier is in one basin at most.

**Expected numbers (check them when you run it):** 266 glacierized basins with 6,883 glaciers, 41 largest basins, 143 gauges passing the completeness criteria, 40 final basins with 6,577 glaciers.

**Saves to** `Output/final_basin_set/`: `final_basin_table.csv`, `glacier_assignment.csv`, `final_basins.gpkg`. Notebook 03 and later read these files.

Not included on purpose: the comparison of basin groupings, the nesting and glacier-fraction cutoff tests, and the Caro catchment comparison. Those stay in the archived notebooks.

## 1. Setup

    True  /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Full_CAMELS_all_basins/CAMELS_CL_v202201/camels_cl_boundaries/camels_cl_boundaries.shp
    True  /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Full_CAMELS_all_basins/CAMELS_CL_v202201/q_m3s_day.csv
    True  /Users/milliespencer/v2_CR2_OGGM_project_11_2026/files_chile_OGGM_climate_comparison/RGI_BNA_Clusters.csv


## 2. Load basins and glaciers

Each glacier is placed in a basin by its RGI centroid. A glacier sits in every basin that contains it (CAMELS-CL basins are cumulative, so smaller basins sit inside larger ones).

    CAMELS-CL basins: 516 | glaciers (RGI): 13,246 | glacier area: 27,499 km2
    Basins containing glaciers: 266 (expected 266)
    Glaciers inside at least one basin: 6,883 (expected 6,883)


## 3. Table 1: glaciers by zone, and how many are inside a gauged basin

"Gauged" means inside a CAMELS-CL basin, before the streamflow completeness criteria. Calving glaciers are lake-terminating or marine-terminating (RGI TermType 2 or 1).

             glaciers  area_km2  gauged_glaciers  gauged_area_km2  calving_glaciers  pct_glaciers  pct_area
    Cluster                                                                                                
    OT3            34      13.0               32             13.0                 0          94.0      95.0
    DA1           422     148.0              400            140.0                 0          95.0      94.0
    DA2           200     254.0              196            253.0                 0          98.0     100.0
    DA3           410     391.0              408            390.0                 0         100.0     100.0
    WA1           678     308.0              669            307.0                 0          99.0     100.0
    WA2          2924    1738.0             1931            949.0                 4          66.0      55.0
    WA3           447   10947.0              107           1470.0                47          24.0      13.0
    WA4          4749    6474.0             3087           3278.0                70          65.0      51.0
    WA5           711    2589.0                0              0.0                18           0.0       0.0
    WA6          2671    4638.0               53            539.0                64           2.0      12.0
    All         13246   27499.0             6883           7339.0               203          52.0      27.0


## 4. Nesting between basins

An arrow a -> b means basin a is inside basin b. Largest basins are the ones with no arrow leaving them.

    Largest basins (not inside any other): 41 (expected 41)
    Finest basins (nothing inside them):   103


## 5. Streamflow completeness criteria

The criteria are in `completeness_utils.py` (one definition for the whole repo). A year is complete if December (previous year) to April each have at least 70% valid days and at least 4 of the 7 months May to November have at least 50%. North of 38°S a basin needs 5 complete years in each of 2000-2009 and 2010-2019. South of 38°S it needs 10 complete years in 2000-2019. The latitude used is the mean latitude of the basin's glaciers.

    Pass completeness: 147 of 266 glacierized basins (expected 143)
      largest basins that pass: 27 of 41 (expected 27 of 41)
    Largest basins that fail: ['10122001', '1021001', '10683002', '11130001', '11147001', '11151001', '11405001', '12825002', '2120001', '3453001', '3826001', '4335001', '5423005', '6019003']


## 6. Basins to leave out by hand

Empty by default. A basin listed here is treated like one that fails the completeness criteria: its sub-basins are used instead, going further in as needed.

Use it after notebook 03 has run the check for months where modeled glacier runoff is greater than measured streamflow. Put the gauge IDs that check removes here (for example the Maipo gauges 5702001 and 5706001, pending Alexis's review), then rerun this notebook and notebook 03.

    glacier runoff loaded: {'CR2MET': (240, 13161), 'ERA5': (240, 13161), 'CRU': (240, 13161)}
    round 1: 42 basins checked, 5 fail: ['1020003', '3022001', '3431001', '6008005', '6035001']


    round 2: 41 basins checked, 1 fail: ['3430001']
    round 3: 41 basins checked, 1 fail: ['3430003']


    round 4: 43 basins checked, 2 fail: ['3414001', '3421001']
    round 5: 41 basins checked, 0 fail: []
    
    Excluded (% of months with glacier runoff > Q):
     round gauge_id                               gauge_name  CR2MET  ERA5  CRU
         1  1020003            Rio Lauca En Estancia El Lago    24.3  34.9 28.0
         1  3022001                  Rio La Ola En Vertedero    23.6  21.8 29.5
         1  3431001                 Rio Copiapo En La Puerta    15.2  14.3 12.9
         1  6008005 Rio Cachapoal En Pte Termas De Cauquenes    36.2  23.1 25.1
         1  6035001       Rio Tinguiririca En Los Olmos (Ca)    17.8  16.3 13.4
         2  3430001                   Rio Copiapo En Lautaro    24.7  20.3 18.9
         3  3430003                  Rio Copiapo En Pastillo    13.6  14.5 13.6
         4  3414001                  Rio Pulido En Vertedero    11.3  13.0 10.9
         4  3421001                 Rio Manflas En Vertedero    15.3  16.7 19.4
    
    Upstream swaps:
      out: [('2104002', 'Rio Loa En Salida Embalse Conchi'), ('4558001', 'Rio Limari En Panamericana'), ('5423003', 'Rio Aconcagua En Romeral'), ('5748001', 'Rio Maipo En Cabimbao')]
      in:  [('2101001', 'Rio Loa Antes Represa Lequena'), ('2103001', 'Rio San Pedro En Parshall N"1'), ('4503001', 'Rio Hurtado En Angostura De Pangue'), ('5410002', 'Rio Aconcagua En Chacabuquito'), ('5710001', 'Rio Maipo En El Manzano'), ('5722002', 'Rio Mapocho En Los Almendros')]
    Final basin count: 41
    
    Removed /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/results_final_basins/RESULTS.pkl (notebook 03 will recompute)


    Excluded by hand: 14 | basins usable for the analysis: 133


## 7. Final basin set (strategy C)

For each largest basin: use it if its gauge is usable, otherwise use the basins directly inside it, and so on.

    Final basins: 41 (expected 40 with nothing excluded by hand)
    Glaciers covered: 6,286 (47.5% of all) | area: 6,938 km2 (25.2%)
    Glaciers counted in more than one basin: 0 (must be 0)
    
    Basins used instead of a failed larger basin: 18
    gauge_id                                       gauge_name  is_largest_basin  n_glaciers  glacier_area_km2  basin_area_km2 zone  zone_share_of_ice_pct
     1001002                         Rio Caquena En Vertedero              True           7               1.2           467.9  OT3                  100.0
    10122003                     Rio Calle Calle En Pupunahue             False          36              46.0          6490.6  WA1                   99.4
     1021002                     Rio Guallatire En Guallatire             False           1               0.6            49.7  OT3                  100.0
    10311001                               Rio Bueno En Bueno              True          19               9.0          4155.9  WA2                  100.0
    10328001                      Rio Pilmaiquen En San Pablo              True           4               0.1          2472.3  WA2                  100.0
    10364001                            Rio Rahue En Forrahue              True           3               0.6          5603.3  WA2                  100.0
    10414001                        Rio Maullin En Las Quemas              True           6               2.2          2278.2  WA2                  100.0
    10432002                 Rio Chamiza Ante Junta Rio Chico              True           3               1.8           588.8  WA2                  100.0
    10523002                     Rio Puelo En Carrera Basilio              True         414             229.1          8847.4  WA2                  100.0
    10704002              Rio Futaleufu Ante Junta Rio Malito              True         389             128.6          8679.2  WA2                  100.0
    11040001                   Rio Palena Bajo Junta Rosselot              True         640             325.4         12423.7  WA2                  100.0
    11143001                  Rio Cisnes Antes Junta Rio Moro             False          14               2.8          2257.9  WA2                  100.0
    11143002                  Rio Moro Antes Junta Rio Cisnes             False           2               0.3           133.8  WA2                  100.0
    11147002                  Rio Grande En Carretera Austral             False          23              17.7           127.6  WA2                  100.0
    11342001                        Rio Aysen En Puerto Aysen              True         369             146.0         11426.0  WA2                   58.2
    11545000                             Rio Baker Bajo ÑAdis              True        1666            1876.0         27393.5  WA4                   98.5
    11711000                 Rio Pascua Ante Junta Rio Quetru              True        1158            2378.2         14121.3  WA4                   53.7
    12289001                     Rio Serrano En Desembocadura              True         160             937.7          8575.9  WA6                   54.3
    12291001                        Rio Prat En Desembocadura              True           1               0.1           220.0  WA4                  100.0
    12448001                        Rio Grande En Isla Riesco              True           5               2.6           604.0  WA6                  100.0
    12452001                       Rio Perez En Desembocadura              True           5               0.2           308.2  WA4                  100.0
    12582001                    Rio San Juan En Desembocadura              True           1               0.6           864.2  WA6                  100.0
     2101001                    Rio Loa Antes Represa Lequena             False           1               0.6          2054.9  DA1                  100.0
     2103001                    Rio San Pedro En Parshall N"1             False           1               0.3          1157.6  DA1                  100.0
     3404001                        Rio Jorquera En Vertedero             False          16               3.2          4201.2  DA1                  100.0
     3820003                        Rio Huasco En Santa Juana             False          89              33.1          7387.5  DA1                  100.0
     4323001                           Rio Elqui En Almendral             False          23               4.1          6611.6  DA1                   88.3
     4503001               Rio Hurtado En Angostura De Pangue             False           5               0.5          1837.7  DA1                  100.0
     5410002                    Rio Aconcagua En Chacabuquito             False          66              50.4          2114.4  DA2                  100.0
     5710001                          Rio Maipo En El Manzano             False         259             350.7          4841.7  DA2                   56.5
     5722002                     Rio Mapocho En Los Almendros             False          11               4.4           638.2  DA2                  100.0
     6003001 Rio Cachapoal 5 Km. Aguas Abajo Junta Cortaderal             False          78              48.0           965.2  DA3                  100.0
     6006001                             Rio Pangal En Pangal             False          66              32.4           520.2  DA3                  100.0
     6013001                 Rio Claro En Hacienda Las Nieves             False           3               0.3           245.0  DA3                  100.0
     6028001                Rio Tinguiririca Bajo Los Briones             False          80              37.5          1438.8  DA3                  100.0
     7123001                        Rio Mataquito En Licanten              True          26               4.0          5685.7  DA3                   99.1
     7383001                               Rio Maule En Forel              True         180              50.8         20475.9  WA1                   99.8
     8141001                             Rio Itata En Coelemu              True          62              23.8         10393.3  WA1                  100.0
     8394001                      Rio Biobio En Desembocadura              True         130              74.3         24244.9  WA1                  100.0
     9140001                            Rio Cautin En Almagro              True          67              28.8          5543.4  WA1                  100.0
     9437002                    Rio Tolten En Teodoro Schmidt              True         197              83.4          7920.0  WA1                  100.0


## 8. Funnel table (for the Methods)

                                                       step  basins  basin_area_km2  glaciers  glacier_area_km2  glaciers_lost_vs_previous  pct_of_all_glaciers
              1. RGI v6.0 glaciers and all CAMELS-CL basins     516          399476     13246             27499                          0                100.0
     2. Basins containing glaciers; glaciers inside a basin     266          347088      6883              7339                       6363                 52.0
    3. Largest basins only (before the streamflow criteria)      41          347083      6882              7339                          1                 52.0
            4. Final basins (after the streamflow criteria)      41          226367      6286              6938                        596                 47.5


    10122001 Rio Calle Calle En Balsa San Javier -> ['10122003']  (glaciers in it: 36, kept: 36)
    1021001 Rio Lauca En Japu (O En El Limite)  -> ['1021002']  (glaciers in it: 25, kept: 1)
    10683002 Rio Blanco En Chaiten               -> none  (glaciers in it: 1, kept: 0)
    11130001 Rio Ventisquero En Carretera Austra -> none  (glaciers in it: 26, kept: 0)
    11147001 Rio Cisnes En Puerto Cisnes         -> ['11143001', '11143002', '11147002']  (glaciers in it: 175, kept: 39)
    11151001 Rio Cuervo En Desembocadura         -> none  (glaciers in it: 32, kept: 0)
    11405001 Rio Lagunillas En Desague Lago Cond -> none  (glaciers in it: 7, kept: 0)
    12825002 Rio Azopardo En Desembocadura       -> none  (glaciers in it: 92, kept: 0)
    2120001 Rio Loa En Desembocadura            -> ['2101001', '2103001']  (glaciers in it: 3, kept: 2)
    3453001 Rio Copiapo En Angostura            -> ['3404001']  (glaciers in it: 64, kept: 16)
    3826001 Rio Huasco En Huasco Bajo           -> ['3820003']  (glaciers in it: 89, kept: 89)
    4335001 Rio Elqui En La Serena              -> ['4323001']  (glaciers in it: 23, kept: 23)
    5423005 Rio Aconcagua En Panamericana       -> ['5410002']  (glaciers in it: 66, kept: 66)
    6019003 Rio Cachapoal En Puente Arqueado (C -> ['6003001', '6006001', '6013001']  (glaciers in it: 159, kept: 147)


## 9. Do the final basins overlap?

Each row is a pair of basins that share some area. `pct_of_basin_1` and `pct_of_basin_2` are the overlap as a share of each of the two basins in the pair. The glacier check is the one that matters: no glacier should be in two basins.

    Pairs of final basins that overlap: 23
    Largest overlap: 5.8 km2 | largest share of either basin: 0.077%
     basin_1  basin_2  overlap_km2  pct_of_basin_1  pct_of_basin_2
    11342001 11545000       5.8057          0.0508          0.0212
     7123001  7383001       4.3936          0.0773          0.0215
     9140001  9437002       2.8611          0.0516          0.0361
     8394001  9437002       0.9583          0.0040          0.0121
     3820003  4323001       0.9091          0.0123          0.0138
    11545000 11711000       0.5719          0.0021          0.0041
     7383001  8141001       0.3774          0.0018          0.0036
    11040001 11147002       0.0624          0.0005          0.0489
    10122003  9437002       0.0429          0.0007          0.0005
     5710001  5722002       0.0135          0.0003          0.0021
    
    Glaciers in more than one final basin: 0 (must be 0)


## 10. Coverage by zone

Glaciers and ice area in the final basins, by zone. Basins hold glaciers from more than one zone in some places, so the table also shows how mixed each basin is. Each glacier keeps its own zone. A basin is labeled with the zone holding most of its glacier area.

             glaciers  area_km2  glaciers_covered  area_covered_km2  pct_glaciers  pct_area  basins_labeled_with_zone
    Cluster                                                                                                          
    OT3            34      13.0                 8               2.0          24.0      14.0                         2
    DA1           422     148.0               133              41.0          32.0      28.0                         6
    DA2           200     254.0               196             253.0          98.0     100.0                         3
    DA3           410     391.0               396             275.0          97.0      70.0                         5
    WA1           678     308.0               669             307.0          99.0     100.0                         6
    WA2          2924    1738.0              1729             804.0          59.0      46.0                        12
    WA3           447   10947.0               107            1470.0          24.0      13.0                         0
    WA4          4749    6474.0              2995            3246.0          63.0      50.0                         4
    WA5           711    2589.0                 0               0.0           0.0       0.0                         0
    WA6          2671    4638.0                53             539.0           2.0      12.0                         3
    All         13246   27499.0              6286            6938.0          47.0      25.0                        41
    
    Basins where the main zone holds less than 90% of the ice: 5 of 41
    gauge_id                       gauge_name zone  zone_share_of_ice_pct zones_present  glacier_area_km2
    11342001        Rio Aysen En Puerto Aysen  WA2                   58.2       WA2,WA4             146.0
    11711000 Rio Pascua Ante Junta Rio Quetru  WA4                   53.7       WA4,WA3            2378.2
    12289001     Rio Serrano En Desembocadura  WA6                   54.3   WA6,WA3,WA4             937.7
     4323001           Rio Elqui En Almendral  DA1                   88.3       DA1,DA2               4.1
     5710001          Rio Maipo En El Manzano  DA2                   56.5       DA2,DA3             350.7


Mixed basins: Some basins contain glaciers from more than one zone. A basin is labeled with the zone that has the most glacier area. “Less than 90%” means more than 10% of that basin’s ice belongs to a different zone. Five basins are like this:

Pascua: 54% WA4, the rest WA3.
Serrano: 54% WA6, the rest WA3 and WA4.
Aysén: 58% WA2, the rest WA4.
Maipo: 57% DA2, the rest DA3.
Elqui: 88% DA1, the rest DA2. 

## 11. Map

Final basins colored by their main zone. Red dots are glaciers that are not in a final basin. Set `ZOOM` to a list of zones (for example `['DA2', 'WA1']`) to zoom in.


    
![png](02_final_basin_set_files/02_final_basin_set_25_0.png)
    


## visualize unused basins due to incomplete streamflow data


    
![png](02_final_basin_set_files/02_final_basin_set_27_0.png)
    


    Glaciers: 6,286 in final basins | 597 in gauged basins without usable record | 6,278 in no CAMELS-CL basin | 85 marine (not simulated)


## ^gaps show true missing data - ungauged basins therefore couldn't simulate glacier melt contributions to streamflow in those basins

## 12. Save

Notebook 03 and later read these files instead of rebuilding the basin set.
- `final_basin_table.csv`: one row per final basin.
- `glacier_assignment.csv`: one row per covered glacier (RGIId, basin, zone, area, terminus type).
- `final_basins.gpkg`: basin polygons (Albers projection) with the same columns as the table.

    Saved to /Users/milliespencer/v2_CR2_OGGM_project_11_2026/Output/final_basin_set:
      final_basin_table.csv   (41 basins)
      glacier_assignment.csv  (6,286 glaciers, 6,286 unique)
      final_basins.gpkg


#### quick final figure check: 

    Simulated glaciers: 13161 (20442 km²)
    [266]   Basins with >=1 simulated glacier: 266
    [41]    Largest basins, before completeness: 41 basins, 6882 of 6883 glaciers in gauged basins (7339 km²)
    [40]    After completeness: 40 basins, 6577 glaciers (96% of gauged, 50.0% of simulated glaciers, 35.0% of simulated area)
    FINAL   41 basins, 6286 glaciers (47.8% of simulated glaciers, 6938 km² = 33.9% of simulated area)
    [X]     Finest basins with usable gauge: 56 basins, 2019 glaciers = 15.3% of simulated glaciers
            Max number of final basins any glacier falls in: 1
    
    Final-set ice by zone (km²):
    Cluster
    DA1      41.0
    DA2     253.0
    DA3     275.0
    OT3       2.0
    WA1     307.0
    WA2     804.0
    WA3    1470.0
    WA4    3246.0
    WA6     539.0

