Births in South Korea fell from about 1 million in 1970 to 230,000 in 2023, then rose two years running to 254,000 in 2025, and January to September 2026 ran 14% above 2025. South Korea's monthly births, marriages and deaths, with the longer history of births and fertility. The latest figures cover September 2026.

## What stands out

South Korea recorded about 220,000 births in January–September 2026, 14% more than in the same months of 2025. The latest complete year still had 42% fewer births than a decade earlier.

## Data

| File | Coverage | Measure |
|---|---|---|
| annual-births.csv | 1970–2025 | Live births, crude birth rate and total fertility rate |
| age-specific-fertility.csv | 1981–2025 | Births per 1,000 women in each five-year age group |
| female-population.csv | 2015–2025 | Mid-year registered female population, thousands |
| monthly-vital-statistics.csv | June 2024–September 2026 | Births, deaths, natural change, marriages, divorces and crude rates |
| monthly-births-cumulative.csv | June 2024–September 2026 | Published monthly and year-to-date birth counts and percentage changes |
| quarterly-vital-statistics.csv | Q3 2024–Q3 2026 | The same vital-statistics measures by quarter |
| annual-vital-statistics.csv | 2020–2025 | The same vital-statistics measures by year |

## Source and licence

Source: South Korea's Ministry of Data and Statistics, [Birth Statistics in 2025](https://mods.go.kr/board.es?act=view&bid=204&list_no=446625&mid=a10301020300), released 26 August 2026, and [September 2026 Population Trends](https://mods.go.kr/board.es?act=view&bid=204&list_no=448084&mid=a10301020100), released 25 November 2026.

Both source releases carry **Korea Open Government Licence Type 1 (attribution)**: the annual release's PDF cover and the monthly release's webpage display that licence. The source documents retain those terms. Our extracted factual tables and original compilation are offered under **CC BY 4.0**, with attribution to the Ministry and DataHub; this does not relabel the source reports as Creative Commons. See [KOGL terms](https://www.kogl.or.kr/info/licenseType1.do) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Method

This is a **frozen snapshot** retrieved on 10 December 2026. There is no automatic refresh. The annual birth figures are final; 2026 monthly and quarterly statistics are provisional. Births and deaths are counted by occurrence, with estimates for late registration; marriages and divorces by registration. The vital-statistics population is Korean nationals, with births and deaths restricted to domestic residents. Marriages include eligible overseas registrations, as the source national-table note specifies.

Run `python3 scripts/build.py` to reproduce the CSVs from the committed text extracts of the source PDFs. The extracts were created with `pdftotext -layout`; the original PDFs are retained in `archive/`. No imputation or interpolation is applied. Full-year, quarterly and year-to-date counts are preserved from their own source rows rather than reconstructed by summing rounded estimates: the displayed 2026 monthly birth counts sum to 218,897, while the Ministry's published January–September total is 218,896. Published natural change can likewise differ by one from subtracting displayed births and deaths. Growth calculations for the headline use the published cumulative totals.

The total fertility rate is a hypothetical lifetime count under that period's age-specific rates, not observed completed family size. Monthly and quarterly crude rates are annualised by the source. Age-specific rates are rounded to one decimal in the release; small changes in the displayed rates may differ from the source's changes calculated before rounding. Female populations are rounded to thousands. Annual fertility and population resources preserve the precision published in the tables.
