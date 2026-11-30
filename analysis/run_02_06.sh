#!/bin/bash
cd /Users/milliespencer/OGGM_CR2_Chile/analysis
LOG=run_log_$(date +%Y-%m-%d_%H%M).txt
for nb in 02_final_basin_set 03_glacier_streamflow_fraction 04_regression_analysis 05_megadrought_analysis 06_key_findings_summary; do
  echo "=== $nb $(date) ===" | tee -a $LOG
  jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 $nb.ipynb >> $LOG 2>&1 || { echo "FAILED: $nb" | tee -a $LOG; break; }
done
echo "=== finished $(date) ===" | tee -a $LOG
