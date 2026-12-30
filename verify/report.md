# Forecast check

Updated 2026-12-30T18:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.20 (-0.1, n=10127) | 1.20 (+0.2, n=5135) | 2.42 (-1.8, n=10763) | 1.62 (-1.2, n=10358) |
| 0-24 h | 2.11 (-0.1, n=3726) | 1.14 (+0.1, n=1883) | 2.28 (-1.7, n=3794) | 1.33 (-0.9, n=3682) |
| 25-48 h | 2.22 (-0.1, n=3383) | 1.18 (+0.2, n=1712) | 2.44 (-1.8, n=3469) | 1.47 (-1.0, n=3339) |
| 49-72 h | 2.31 (+0.1, n=3018) | 1.30 (+0.4, n=1540) | 2.57 (-1.9, n=3500) | 2.09 (-1.6, n=3337) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.35 (+2.3, n=2826) | 0.96 (+0.6, n=1434) | 1.65 (-1.6, n=3001) | 1.57 (-1.3, n=2894) |
| Sinj | 2.48 (-0.4, n=353) | 2.41 (+0.2, n=180) | 3.42 (-2.4, n=379) | 2.44 (+0.1, n=356) |
| Makarska | 3.16 (-3.1, n=2826) | 1.38 (+0.1, n=1434) | 4.46 (-4.5, n=3001) | 2.09 (-2.0, n=2894) |
| Hvar | 1.18 (-0.1, n=2825) | 1.06 (+0.1, n=1433) | 1.27 (-0.5, n=2999) | 1.33 (-0.9, n=2893) |
| Komiža | 1.98 (+1.5, n=1297) | 1.33 (-0.0, n=654) | 1.91 (+0.8, n=1383) | 1.13 (-0.1, n=1321) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5385) | caught 61%, false 42%, 0.10 mm (n=2662) | caught 90%, false 64%, 0.12 mm (n=5698) | caught 52%, false 55%, 0.09 mm (n=5645) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1964) | caught 63%, false 33%, 0.13 mm (n=970) | caught 91%, false 62%, 0.18 mm (n=2000) | caught 59%, false 48%, 0.14 mm (n=1988) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1778) | caught 61%, false 50%, 0.12 mm (n=880) | caught 93%, false 61%, 0.12 mm (n=1820) | caught 51%, false 56%, 0.10 mm (n=1799) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1643) | caught 33%, false 70%, 0.04 mm (n=812) | caught 72%, false 82%, 0.05 mm (n=1878) | caught 12%, false 92%, 0.03 mm (n=1858) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=13800) | caught 44%, false 35%, 0.20 mm (n=6810) | caught 78%, false 52%, 0.21 mm (n=14630) | caught 45%, false 41%, 0.21 mm (n=14470) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5080) | caught 48%, false 26%, 0.31 mm (n=2510) | caught 81%, false 43%, 0.32 mm (n=5175) | caught 50%, false 31%, 0.33 mm (n=5140) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4600) | caught 45%, false 40%, 0.18 mm (n=2270) | caught 81%, false 53%, 0.24 mm (n=4720) | caught 45%, false 46%, 0.22 mm (n=4660) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4120) | caught 12%, false 82%, 0.07 mm (n=2030) | caught 52%, false 79%, 0.08 mm (n=4735) | caught 16%, false 79%, 0.06 mm (n=4670) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.8, n=2647) | 1.76 (-0.9, n=1434) | 1.75 (-1.2, n=3001) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
