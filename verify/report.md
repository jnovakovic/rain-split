# Forecast check

Updated 2026-12-29T12:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.13 (-0.1, n=8864) | 1.16 (+0.1, n=4493) | 2.49 (-1.9, n=9421) | 1.62 (-1.2, n=9022) |
| 0-24 h | 2.03 (-0.1, n=3298) | 1.09 (+0.0, n=1669) | 2.29 (-1.7, n=3363) | 1.33 (-1.0, n=3254) |
| 25-48 h | 2.14 (-0.1, n=2955) | 1.15 (+0.1, n=1498) | 2.52 (-2.0, n=3041) | 1.46 (-1.0, n=2911) |
| 49-72 h | 2.24 (+0.1, n=2611) | 1.28 (+0.3, n=1326) | 2.69 (-2.1, n=3017) | 2.13 (-1.6, n=2857) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=2472) | 0.92 (+0.6, n=1254) | 1.73 (-1.7, n=2626) | 1.63 (-1.4, n=2519) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.0, n=329) | 2.18 (-0.3, n=307) |
| Makarska | 3.05 (-3.0, n=2472) | 1.29 (-0.1, n=1254) | 4.67 (-4.7, n=2626) | 2.09 (-2.0, n=2519) |
| Hvar | 1.09 (-0.0, n=2471) | 1.06 (-0.0, n=1253) | 1.21 (-0.5, n=2624) | 1.28 (-0.8, n=2518) |
| Komiža | 2.07 (+1.6, n=1143) | 1.36 (+0.0, n=576) | 1.94 (+0.8, n=1216) | 1.17 (-0.0, n=1159) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4665) | caught 61%, false 42%, 0.11 mm (n=2302) | caught 90%, false 64%, 0.13 mm (n=4948) | caught 52%, false 55%, 0.10 mm (n=4895) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1724) | caught 63%, false 33%, 0.15 mm (n=850) | caught 91%, false 62%, 0.20 mm (n=1760) | caught 59%, false 48%, 0.16 mm (n=1748) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1538) | caught 61%, false 50%, 0.14 mm (n=760) | caught 93%, false 61%, 0.14 mm (n=1580) | caught 51%, false 56%, 0.12 mm (n=1559) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1403) | caught 33%, false 70%, 0.05 mm (n=692) | caught 72%, false 82%, 0.05 mm (n=1608) | caught 12%, false 92%, 0.03 mm (n=1588) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12000) | caught 44%, false 35%, 0.23 mm (n=5910) | caught 78%, false 52%, 0.25 mm (n=12755) | caught 45%, false 41%, 0.24 mm (n=12595) |
| 0-24 h | caught 38%, false 29%, 0.40 mm (n=4480) | caught 48%, false 26%, 0.36 mm (n=2210) | caught 81%, false 43%, 0.36 mm (n=4575) | caught 50%, false 31%, 0.37 mm (n=4540) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=4000) | caught 45%, false 40%, 0.20 mm (n=1970) | caught 81%, false 53%, 0.27 mm (n=4120) | caught 45%, false 46%, 0.26 mm (n=4060) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3520) | caught 12%, false 82%, 0.08 mm (n=1730) | caught 52%, false 79%, 0.09 mm (n=4060) | caught 16%, false 79%, 0.07 mm (n=3995) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-1.0, n=2317) | 1.85 (-1.1, n=1254) | 1.84 (-1.3, n=2626) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
