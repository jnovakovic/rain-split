# Forecast check

Updated 2026-12-31T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.14 (-0.1, n=11111) | 1.18 (+0.2, n=5627) | 2.38 (-1.8, n=11794) | 1.58 (-1.1, n=11380) |
| 0-24 h | 2.06 (-0.1, n=4054) | 1.12 (+0.1, n=2047) | 2.25 (-1.7, n=4125) | 1.30 (-0.9, n=4010) |
| 25-48 h | 2.15 (-0.1, n=3711) | 1.16 (+0.2, n=1876) | 2.40 (-1.8, n=3797) | 1.42 (-1.0, n=3667) |
| 49-72 h | 2.23 (+0.1, n=3346) | 1.26 (+0.3, n=1704) | 2.51 (-1.9, n=3872) | 2.03 (-1.5, n=3703) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.28 (+2.3, n=3102) | 0.98 (+0.7, n=1572) | 1.61 (-1.5, n=3290) | 1.48 (-1.2, n=3181) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.11 (-3.1, n=3102) | 1.35 (-0.0, n=1572) | 4.46 (-4.5, n=3290) | 2.11 (-2.0, n=3181) |
| Hvar | 1.10 (-0.1, n=3089) | 1.02 (+0.0, n=1565) | 1.21 (-0.5, n=3276) | 1.28 (-0.8, n=3167) |
| Komiža | 1.90 (+1.5, n=1429) | 1.29 (-0.1, n=720) | 1.80 (+0.7, n=1521) | 1.10 (-0.0, n=1458) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 60%, 0.08 mm (n=5937) | caught 61%, false 48%, 0.09 mm (n=2938) | caught 90%, false 74%, 0.12 mm (n=6276) | caught 51%, false 61%, 0.09 mm (n=6219) |
| 0-24 h | caught 37%, false 48%, 0.14 mm (n=2148) | caught 63%, false 35%, 0.12 mm (n=1062) | caught 91%, false 68%, 0.18 mm (n=2186) | caught 57%, false 50%, 0.13 mm (n=2172) |
| 25-48 h | caught 11%, false 77%, 0.07 mm (n=1962) | caught 63%, false 56%, 0.11 mm (n=972) | caught 93%, false 71%, 0.13 mm (n=2004) | caught 49%, false 60%, 0.09 mm (n=1983) |
| 49-72 h | caught 17%, false 86%, 0.02 mm (n=1827) | caught 36%, false 80%, 0.04 mm (n=904) | caught 76%, false 90%, 0.07 mm (n=2086) | caught 14%, false 95%, 0.03 mm (n=2064) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 47%, 0.20 mm (n=15180) | caught 38%, false 40%, 0.18 mm (n=7500) | caught 73%, false 60%, 0.21 mm (n=16075) | caught 41%, false 50%, 0.20 mm (n=15905) |
| 0-24 h | caught 36%, false 33%, 0.33 mm (n=5540) | caught 44%, false 27%, 0.29 mm (n=2740) | caught 78%, false 48%, 0.30 mm (n=5640) | caught 48%, false 37%, 0.31 mm (n=5600) |
| 25-48 h | caught 15%, false 65%, 0.19 mm (n=5060) | caught 39%, false 46%, 0.17 mm (n=2500) | caught 76%, false 59%, 0.23 mm (n=5180) | caught 41%, false 53%, 0.21 mm (n=5120) |
| 49-72 h | caught 8%, false 83%, 0.05 mm (n=4580) | caught 10%, false 84%, 0.07 mm (n=2260) | caught 49%, false 83%, 0.09 mm (n=5255) | caught 18%, false 83%, 0.06 mm (n=5185) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2900) | 1.80 (-0.9, n=1572) | 1.83 (-1.3, n=3290) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
