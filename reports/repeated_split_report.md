# Repeated Engine-Level Split Comparison

Preserved baseline: seed 42, 80 train engines and 20 validation engines.
The baseline remains the project preprocessing split.

| Split | Seed | Train engines | Validation engines | Train rows | Validation rows | Overlap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 42 | 80 | 20 | 16561 | 4070 | 0 |
| Repeat 1 | 3444837047 | 80 | 20 | 16397 | 4234 | 0 |
| Repeat 2 | 2669555309 | 80 | 20 | 16395 | 4236 | 0 |
| Repeat 3 | 2046530742 | 80 | 20 | 16544 | 4087 | 0 |
| Repeat 4 | 3581440988 | 80 | 20 | 16587 | 4044 | 0 |
| Repeat 5 | 1691623607 | 80 | 20 | 16766 | 3865 | 0 |

Full train and validation engine ID lists for every split are in `repeated_split_report.json`.
All five repeated splits use complete engine groups; the official test data is not passed to the splitter.
