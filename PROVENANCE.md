# Source provenance

Frozen snapshot retrieved 10 December 2026. SHA-256 values for every archive file are recorded in source-manifest.json and checked by scripts/build.py before extraction. No values are sourced from search snippets or media summaries.

| File in archive/ | Primary URL | Date | Use |
|---|---|---|---|
| births-2025-korean.pdf / .txt | https://mods.go.kr/boardDownload.es?bid=204&list_no=446625&seq=1 | 2026-08-26 | Final annual births/TFR, printed p. 32 (PDF p. 37); age-specific fertility, printed p. 33 (PDF p. 38); female population, printed p. 40 (PDF p. 45). |
| births-2025-korean-page.html | https://mods.go.kr/board.es?act=view&bid=204&list_no=446625&mid=a10301020300 | 2026-08-26 | Annual release metadata; points to the attachment's licence. |
| september-2026.pdf / .txt | https://mods.go.kr/boardDownload.es?bid=204&list_no=448084&seq=1 | 2026-11-25 | National summary: printed p. 18 (PDF p. 22). Cumulative births: printed p. 19 (PDF p. 23). Births/deaths occurrence basis; marriages/divorces registration basis; provisional and rounding notes in opening pages. |
| september-2026-page.html | https://mods.go.kr/board.es?act=view&bid=204&list_no=448084&mid=a10301020100 | 2026-11-25 | Release metadata and explicit KOGL Type 1 mark. |
| kogl-type1.html | https://www.kogl.or.kr/info/licenseType1.do | Retrieved 2026-12-10 | Actual source licence: attribution required; reuse, commercial reuse and derivative works allowed. |
| births-2025-cover.png | Rendered from annual Korean PDF p. 1 | Generated 2026-12-10 | Visually inspected KOGL OPEN attribution-only mark at bottom right. |

The September release page says `공공누리 1유형(출처표시) 공공저작물 자유이용허락` and displays `openright_01.svg`: KOGL Type 1, attribution. The annual page refers to the attachment's licence; the annual PDF's cover displays the KOGL OPEN mark with the single attribution-person symbol. Source reports retain KOGL Type 1. CC BY 4.0 covers only our extracted factual tables and original compilation, not a purported Creative Commons relicensing of the Ministry's source reports.

Original text extraction: `pdftotext -layout <report.pdf> <report.txt>` using Poppler. The committed extracts make the subsequent CSV build independent of PDF parser version. Source tables are selected by unique content markers, parsed without imputation, checked for expected field counts and row counts, then emitted as CSV. Scripts preserve source precision, including independently rounded totals that do not exactly equal sums of component estimates. The README documents the 218,896 published January–September 2026 total versus 218,897 sum of displayed monthly estimates.

Factory inventory/publications were checked before creating the dataset. Existing international birth-rates and UN world-population-prospects assets do not duplicate this latest national monthly release and age-specific detail. `dataset-check --new --prepublish` confirmed the proposed core name was free before publication; root rechecks live state during publishing.
