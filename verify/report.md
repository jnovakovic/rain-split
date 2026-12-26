# Forecast check

Updated 2026-12-26T08:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=5572) | 1.07 (+0.0, n=2849) | 2.32 (-1.9, n=5985) | 1.65 (-1.3, n=5600) |
| 0-24 h | 1.81 (-0.3, n=2198) | 0.98 (-0.1, n=1121) | 2.09 (-1.7, n=2259) | 1.35 (-1.1, n=2158) |
| 25-48 h | 2.05 (-0.5, n=1859) | 1.03 (-0.0, n=950) | 2.36 (-1.9, n=1945) | 1.54 (-1.2, n=1815) |
| 49-72 h | 2.15 (-0.2, n=1515) | 1.25 (+0.3, n=778) | 2.56 (-2.1, n=1781) | 2.17 (-1.7, n=1627) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1559) | 1.00 (+0.8, n=798) | 1.38 (-1.3, n=1673) | 1.59 (-1.3, n=1569) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.17 (-3.2, n=214) | 1.72 (-0.9, n=196) |
| Makarska | 3.17 (-3.2, n=1559) | 1.14 (-0.4, n=798) | 4.73 (-4.7, n=1673) | 2.26 (-2.2, n=1569) |
| Hvar | 0.99 (-0.3, n=1558) | 0.91 (-0.2, n=797) | 1.02 (-0.7, n=1671) | 1.34 (-1.0, n=1568) |
| Komiža | 1.83 (+1.2, n=698) | 1.30 (-0.0, n=354) | 1.70 (+0.9, n=754) | 1.12 (-0.1, n=698) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2839) | caught 61%, false 42%, 0.19 mm (n=1390) | caught 90%, false 64%, 0.21 mm (n=3042) | caught 52%, false 55%, 0.17 mm (n=2995) |
| 0-24 h | caught 36%, false 44%, 0.27 mm (n=1114) | caught 63%, false 33%, 0.24 mm (n=546) | caught 91%, false 62%, 0.31 mm (n=1146) | caught 59%, false 48%, 0.25 mm (n=1140) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=930) | caught 61%, false 50%, 0.23 mm (n=456) | caught 93%, false 61%, 0.22 mm (n=972) | caught 51%, false 56%, 0.19 mm (n=951) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=795) | caught 33%, false 70%, 0.08 mm (n=388) | caught 72%, false 82%, 0.09 mm (n=924) | caught 12%, false 92%, 0.06 mm (n=904) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.39 mm (n=7435) | caught 45%, false 35%, 0.37 mm (n=3630) | caught 79%, false 52%, 0.39 mm (n=7990) | caught 46%, false 41%, 0.38 mm (n=7845) |
| 0-24 h | caught 39%, false 29%, 0.60 mm (n=2955) | caught 48%, false 26%, 0.54 mm (n=1450) | caught 82%, false 43%, 0.54 mm (n=3040) | caught 51%, false 31%, 0.56 mm (n=3020) |
| 25-48 h | caught 17%, false 57%, 0.38 mm (n=2480) | caught 46%, false 40%, 0.33 mm (n=1210) | caught 83%, false 53%, 0.43 mm (n=2600) | caught 46%, false 46%, 0.41 mm (n=2540) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2000) | caught 14%, false 82%, 0.15 mm (n=970) | caught 56%, false 79%, 0.16 mm (n=2350) | caught 17%, false 79%, 0.11 mm (n=2285) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.7, n=1480) | 1.90 (-0.8, n=798) | 1.95 (-1.3, n=1673) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
