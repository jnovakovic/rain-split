# Forecast check

Updated 2026-12-30T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.18 (-0.0, n=9467) | 1.20 (+0.2, n=4805) | 2.47 (-1.8, n=10088) | 1.61 (-1.2, n=9669) |
| 0-24 h | 2.09 (-0.1, n=3506) | 1.13 (+0.1, n=1773) | 2.29 (-1.7, n=3585) | 1.32 (-1.0, n=3462) |
| 25-48 h | 2.19 (-0.1, n=3163) | 1.19 (+0.2, n=1602) | 2.48 (-1.9, n=3249) | 1.45 (-1.0, n=3119) |
| 49-72 h | 2.28 (+0.1, n=2798) | 1.32 (+0.3, n=1430) | 2.65 (-2.0, n=3254) | 2.10 (-1.6, n=3088) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.31 (+2.3, n=2646) | 0.93 (+0.6, n=1344) | 1.69 (-1.6, n=2817) | 1.61 (-1.4, n=2706) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=355) | 2.25 (-0.2, n=331) |
| Makarska | 3.10 (-3.1, n=2646) | 1.36 (+0.0, n=1344) | 4.55 (-4.6, n=2817) | 2.08 (-2.0, n=2706) |
| Hvar | 1.14 (+0.0, n=2645) | 1.11 (+0.1, n=1343) | 1.27 (-0.4, n=2815) | 1.27 (-0.8, n=2705) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1284) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5025) | caught 61%, false 42%, 0.11 mm (n=2482) | caught 90%, false 64%, 0.12 mm (n=5330) | caught 52%, false 55%, 0.10 mm (n=5269) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1844) | caught 63%, false 33%, 0.14 mm (n=910) | caught 91%, false 62%, 0.19 mm (n=1886) | caught 59%, false 48%, 0.15 mm (n=1868) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1658) | caught 61%, false 50%, 0.13 mm (n=820) | caught 93%, false 61%, 0.13 mm (n=1700) | caught 51%, false 56%, 0.11 mm (n=1679) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1523) | caught 33%, false 70%, 0.04 mm (n=752) | caught 72%, false 82%, 0.05 mm (n=1744) | caught 12%, false 92%, 0.03 mm (n=1722) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12900) | caught 44%, false 35%, 0.21 mm (n=6360) | caught 78%, false 52%, 0.23 mm (n=13710) | caught 45%, false 41%, 0.22 mm (n=13530) |
| 0-24 h | caught 38%, false 29%, 0.37 mm (n=4780) | caught 48%, false 26%, 0.33 mm (n=2360) | caught 81%, false 43%, 0.33 mm (n=4890) | caught 50%, false 31%, 0.35 mm (n=4840) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4300) | caught 45%, false 40%, 0.19 mm (n=2120) | caught 81%, false 53%, 0.25 mm (n=4420) | caught 45%, false 46%, 0.24 mm (n=4360) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3820) | caught 12%, false 82%, 0.08 mm (n=1880) | caught 52%, false 79%, 0.08 mm (n=4400) | caught 16%, false 79%, 0.06 mm (n=4330) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.9, n=2482) | 1.78 (-1.0, n=1344) | 1.78 (-1.2, n=2817) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
