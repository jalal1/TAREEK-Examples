#!/bin/bash
# Run Task B on a many-core server: one process per target region, 6 threads each.
# Usage: bash run_task_b_server.sh PYTHON   (from the benchmark/ folder; needs data/links/)
PY=${1:-python3}
export OMP_NUM_THREADS=6 MKL_NUM_THREADS=6
mkdir -p ../data/task_b_parts logs
for r in $($PY -c "import pandas as pd; print(' '.join(pd.read_csv('../data/regions.csv').region))"); do
  $PY -u task_b.py --target=$r > logs/task_b_$r.log 2>&1 &
done
wait
$PY task_b.py --merge > logs/task_b_merge.log 2>&1
echo done
