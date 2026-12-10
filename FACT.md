# Independent publication number check

Dataset publication check: PASS by independent second-agent astra-stories root on 10 December 2026. Root read original annual PDF page37 and September PDF page23, independently recomputed +14.25052063% and −41.98690753%, visually checked annual cover KOGL1 mark, and inspected September release and KOGL1 terms. Frozen source totals and rounding discrepancies retained. Story review is separate.

## Striking README claim

“South Korea recorded about 220,000 births in January–September 2026, 14% more than in the same months of 2025. The latest complete year still had 42% fewer births than a decade earlier.”

Exact inputs: 2026-09 published year_to_date_births = 218896; 2025-09 = 191593; growth = 14.250520634887497%. Annual births: 2025 = 254341; 2015 = 438420; difference = −41.98690753159071%.

Independent command (read generated CSVs; do not rely on statistics.json):

```sh
python3 - <<'PY'
import csv
from pathlib import Path
r=Path('.')
a={row['year']:row for row in csv.DictReader((r/'data/annual-births.csv').open())}
m={row['month']:row for row in csv.DictReader((r/'data/monthly-births-cumulative.csv').open())}
new=int(m['2026-09']['year_to_date_births']);old=int(m['2025-09']['year_to_date_births'])
print('Jan–Sep:',old,new,'change percent',(new/old-1)*100)
print('2025 vs 2015:',a['2025']['births'],a['2015']['births'],(int(a['2025']['births'])/int(a['2015']['births'])-1)*100)
PY
```

Compare with primary source PDF, not only generated data: September release Table 1, printed p. 2 (PDF p. 6), and national cumulative-birth table, printed p. 19 (PDF p. 23); annual final release statistical Table 1, printed p. 32 (PDF p. 37). PDFs, layout-preserving text, and original source pages are saved in archive/ with source-manifest.json SHA-256 values. Coverage, units, provisional status and rounding are documented in README.md.

The sum of published monthly 2026 estimates is 218897; the source cumulative total is 218896. Keep the published cumulative total for the claim. This is a source rounding difference, not a row to “fix”.

## Rights and validation

The annual report PDF cover carries KOGL Type 1; the September release page explicitly carries the same attribution-only licence. README attributes the Ministry and links both sources. Actual source terms are KOGL Type 1; CC BY 4.0 is declared only for our extracted factual compilation, never for the source PDFs. This distinction was accepted by root under standing decision rights.

`python3 scripts/build.py` verifies frozen-input SHA-256 values and rebuilds all seven CSVs. `node /Users/rgrp/src/datasets/datapressr/scripts/dataset-check.mjs . --new --prepublish` passed with 0 errors, 0 warnings on 10 December 2026. Metadata includes typed schemas, primary keys, frozen upkeep, two monochrome Plot views, check-on-push workflow and DataHub content exclusions. A second identical build preserves all CSV hashes.

## Root outline check already recorded

Root independently reproduced the two headline calculations, age-rate comparisons and latest-quarter marriages before approving the outline (base Factory commit 94a5e01, outline SHA 57490f5c29acbbb7bf9614b4f6231160ace66f1e50dafd6c2a2f8d5ff3a98d07). Root must record its independent dataset publication check and final verdict in Beads before anything public; this file does not impersonate that verdict.
