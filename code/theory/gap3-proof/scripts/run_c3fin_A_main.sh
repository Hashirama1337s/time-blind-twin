#!/bin/bash
# BAR-C3FIN main Check A / A^r runs, world 6001, cuts 0-2, prime index 0, all 28 K-charts, sequential.
# Kill conditions (enforced by the lead's watcher): any single chart > 600 s (probe: ~50 s), or one run > 60 min,
# or Singular RSS > 5 GB (ulimit -v 6 GB is the hard cap).
cd "$(dirname "$0")/.."
for job in "0 A" "0 Ar" "1 A" "1 Ar" "2 A" "2 Ar"; do
  set -- $job
  echo "START cut=$1 check=$2"
  python scripts/c3fin_A2.py 6001 $1 0 $2 0 28 2>&1 | tail -4
  echo "END cut=$1 check=$2"
done
echo ALLDONE
