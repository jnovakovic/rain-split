# Forecast check

Updated 2026-12-25T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=4736) | 1.07 (+0.2, n=2429) | 2.21 (-1.8, n=5117) | 1.54 (-1.2, n=4726) |
| 0-24 h | 1.76 (-0.3, n=1922) | 0.97 (-0.0, n=981) | 2.01 (-1.6, n=1987) | 1.26 (-1.0, n=1878) |
| 25-48 h | 2.02 (-0.4, n=1579) | 1.02 (+0.2, n=810) | 2.25 (-1.8, n=1665) | 1.46 (-1.1, n=1535) |
| 49-72 h | 2.16 (-0.1, n=1235) | 1.27 (+0.5, n=638) | 2.43 (-1.9, n=1465) | 2.03 (-1.5, n=1313) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=1320) | 1.07 (+1.0, n=678) | 1.20 (-1.1, n=1426) | 1.37 (-1.0, n=1319) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.13 (-3.1, n=177) | 1.96 (-0.9, n=159) |
| Makarska | 3.02 (-3.0, n=1320) | 1.08 (-0.2, n=678) | 4.52 (-4.5, n=1426) | 2.12 (-2.1, n=1319) |
| Hvar | 0.98 (-0.3, n=1319) | 0.87 (-0.1, n=677) | 1.00 (-0.7, n=1424) | 1.28 (-0.8, n=1318) |
| Komiža | 1.80 (+1.2, n=615) | 1.32 (+0.0, n=312) | 1.74 (+0.9, n=664) | 1.12 (-0.2, n=611) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.20 mm (n=2361) | caught 61%, false 42%, 0.23 mm (n=1150) | caught 90%, false 64%, 0.26 mm (n=2548) | caught 52%, false 55%, 0.21 mm (n=2495) |
| 0-24 h | caught 36%, false 44%, 0.31 mm (n=956) | caught 63%, false 33%, 0.28 mm (n=466) | caught 91%, false 62%, 0.35 mm (n=992) | caught 59%, false 48%, 0.29 mm (n=980) |
| 25-48 h | caught 10%, false 73%, 0.18 mm (n=770) | caught 61%, false 50%, 0.27 mm (n=376) | caught 93%, false 61%, 0.27 mm (n=812) | caught 51%, false 56%, 0.23 mm (n=791) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=635) | caught 33%, false 70%, 0.11 mm (n=308) | caught 72%, false 82%, 0.11 mm (n=744) | caught 12%, false 92%, 0.07 mm (n=724) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.47 mm (n=6240) | caught 45%, false 35%, 0.44 mm (n=3030) | caught 79%, false 52%, 0.46 mm (n=6755) | caught 46%, false 40%, 0.45 mm (n=6595) |
| 0-24 h | caught 39%, false 29%, 0.70 mm (n=2560) | caught 48%, false 26%, 0.63 mm (n=1250) | caught 82%, false 43%, 0.62 mm (n=2655) | caught 51%, false 30%, 0.64 mm (n=2620) |
| 25-48 h | caught 17%, false 57%, 0.45 mm (n=2080) | caught 46%, false 40%, 0.40 mm (n=1010) | caught 83%, false 53%, 0.51 mm (n=2200) | caught 46%, false 45%, 0.49 mm (n=2140) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1600) | caught 14%, false 82%, 0.19 mm (n=770) | caught 56%, false 78%, 0.19 mm (n=1900) | caught 17%, false 79%, 0.14 mm (n=1835) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.5, n=1261) | 1.71 (-0.6, n=678) | 1.72 (-1.0, n=1426) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
