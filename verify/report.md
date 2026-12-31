# Forecast check

Updated 2026-12-31T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10448) | 1.19 (+0.2, n=5297) | 2.42 (-1.8, n=11093) | 1.61 (-1.2, n=10694) |
| 0-24 h | 2.12 (-0.1, n=3831) | 1.13 (+0.1, n=1937) | 2.27 (-1.7, n=3893) | 1.33 (-0.9, n=3790) |
| 25-48 h | 2.22 (-0.1, n=3491) | 1.17 (+0.2, n=1766) | 2.43 (-1.8, n=3577) | 1.46 (-1.0, n=3447) |
| 49-72 h | 2.31 (+0.1, n=3126) | 1.28 (+0.4, n=1594) | 2.56 (-1.9, n=3623) | 2.08 (-1.5, n=3457) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.33 (+2.3, n=2921) | 0.96 (+0.6, n=1482) | 1.64 (-1.6, n=3098) | 1.53 (-1.3, n=2994) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.40 (-2.4, n=392) | 2.42 (+0.1, n=368) |
| Makarska | 3.20 (-3.2, n=2921) | 1.36 (+0.0, n=1482) | 4.48 (-4.5, n=3098) | 2.11 (-2.0, n=2994) |
| Hvar | 1.15 (-0.1, n=2908) | 1.04 (+0.1, n=1475) | 1.24 (-0.5, n=3085) | 1.32 (-0.9, n=2980) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1420) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5575) | caught 61%, false 43%, 0.10 mm (n=2758) | caught 90%, false 65%, 0.11 mm (n=5892) | caught 52%, false 57%, 0.09 mm (n=5845) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=2026) | caught 63%, false 33%, 0.13 mm (n=1002) | caught 91%, false 62%, 0.17 mm (n=2058) | caught 59%, false 48%, 0.14 mm (n=2052) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1842) | caught 61%, false 52%, 0.11 mm (n=912) | caught 93%, false 61%, 0.12 mm (n=1884) | caught 51%, false 57%, 0.10 mm (n=1863) |
| 49-72 h | caught 11%, false 60%, 0.01 mm (n=1707) | caught 33%, false 70%, 0.04 mm (n=844) | caught 72%, false 83%, 0.05 mm (n=1950) | caught 12%, false 93%, 0.03 mm (n=1930) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=14275) | caught 44%, false 36%, 0.19 mm (n=7050) | caught 78%, false 53%, 0.21 mm (n=15115) | caught 45%, false 43%, 0.20 mm (n=14970) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5235) | caught 48%, false 26%, 0.30 mm (n=2590) | caught 81%, false 43%, 0.31 mm (n=5320) | caught 50%, false 31%, 0.32 mm (n=5300) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4760) | caught 45%, false 41%, 0.17 mm (n=2350) | caught 81%, false 54%, 0.23 mm (n=4880) | caught 45%, false 47%, 0.22 mm (n=4820) |
| 49-72 h | caught 6%, false 82%, 0.05 mm (n=4280) | caught 12%, false 82%, 0.07 mm (n=2110) | caught 52%, false 80%, 0.08 mm (n=4915) | caught 16%, false 82%, 0.05 mm (n=4850) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.7, n=2734) | 1.76 (-0.9, n=1482) | 1.76 (-1.2, n=3098) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
