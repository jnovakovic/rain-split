# Forecast check

Updated 2026-12-28T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.03 (-0.1, n=7935) | 1.15 (+0.1, n=4031) | 2.49 (-2.0, n=8444) | 1.62 (-1.2, n=8060) |
| 0-24 h | 1.93 (-0.2, n=2985) | 1.07 (-0.1, n=1515) | 2.27 (-1.8, n=3041) | 1.34 (-1.0, n=2946) |
| 25-48 h | 2.06 (-0.2, n=2647) | 1.13 (+0.0, n=1344) | 2.53 (-2.1, n=2733) | 1.45 (-1.0, n=2603) |
| 49-72 h | 2.12 (+0.0, n=2303) | 1.28 (+0.2, n=1172) | 2.71 (-2.2, n=2670) | 2.14 (-1.6, n=2511) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.12 (+2.1, n=2207) | 0.95 (+0.6, n=1122) | 1.64 (-1.6, n=2348) | 1.65 (-1.4, n=2244) |
| Sinj | 2.15 (-1.2, n=281) | 1.83 (-0.6, n=144) | 3.55 (-3.5, n=302) | 1.97 (-0.8, n=282) |
| Makarska | 2.93 (-2.9, n=2207) | 1.29 (-0.2, n=1122) | 4.83 (-4.8, n=2348) | 2.10 (-2.0, n=2244) |
| Hvar | 1.07 (-0.1, n=2206) | 1.04 (-0.1, n=1121) | 1.18 (-0.7, n=2346) | 1.30 (-0.8, n=2243) |
| Komiža | 1.94 (+1.4, n=1034) | 1.33 (-0.1, n=522) | 1.83 (+0.7, n=1100) | 1.14 (-0.1, n=1047) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4135) | caught 61%, false 42%, 0.13 mm (n=2038) | caught 90%, false 64%, 0.15 mm (n=4392) | caught 52%, false 55%, 0.12 mm (n=4345) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1546) | caught 63%, false 33%, 0.17 mm (n=762) | caught 91%, false 62%, 0.22 mm (n=1578) | caught 59%, false 48%, 0.18 mm (n=1572) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1362) | caught 61%, false 50%, 0.15 mm (n=672) | caught 93%, false 61%, 0.15 mm (n=1404) | caught 51%, false 56%, 0.13 mm (n=1383) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1227) | caught 33%, false 70%, 0.05 mm (n=604) | caught 72%, false 82%, 0.06 mm (n=1410) | caught 12%, false 92%, 0.04 mm (n=1390) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.27 mm (n=10675) | caught 44%, false 35%, 0.25 mm (n=5250) | caught 78%, false 52%, 0.28 mm (n=11365) | caught 45%, false 41%, 0.27 mm (n=11220) |
| 0-24 h | caught 38%, false 29%, 0.44 mm (n=4035) | caught 48%, false 26%, 0.40 mm (n=1990) | caught 81%, false 43%, 0.40 mm (n=4120) | caught 50%, false 31%, 0.41 mm (n=4100) |
| 25-48 h | caught 17%, false 57%, 0.26 mm (n=3560) | caught 45%, false 40%, 0.23 mm (n=1750) | caught 81%, false 53%, 0.31 mm (n=3680) | caught 45%, false 46%, 0.29 mm (n=3620) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=3080) | caught 12%, false 82%, 0.10 mm (n=1510) | caught 52%, false 79%, 0.10 mm (n=3565) | caught 16%, false 79%, 0.07 mm (n=3500) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.03 (-1.0, n=2074) | 1.90 (-1.0, n=1122) | 1.92 (-1.4, n=2348) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
