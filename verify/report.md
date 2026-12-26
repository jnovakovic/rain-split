# Forecast check

Updated 2026-12-26T09:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.99 (-0.3, n=5624) | 1.07 (+0.0, n=2873) | 2.32 (-1.9, n=6029) | 1.66 (-1.3, n=5648) |
| 0-24 h | 1.82 (-0.3, n=2218) | 0.98 (-0.1, n=1129) | 2.10 (-1.7, n=2267) | 1.35 (-1.1, n=2174) |
| 25-48 h | 2.06 (-0.5, n=1875) | 1.03 (-0.0, n=958) | 2.36 (-1.9, n=1961) | 1.55 (-1.2, n=1831) |
| 49-72 h | 2.16 (-0.2, n=1531) | 1.25 (+0.2, n=786) | 2.56 (-2.1, n=1801) | 2.18 (-1.7, n=1643) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1572) | 1.00 (+0.8, n=804) | 1.39 (-1.3, n=1684) | 1.60 (-1.3, n=1581) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.17 (-3.2, n=214) | 1.72 (-0.9, n=196) |
| Makarska | 3.18 (-3.2, n=1572) | 1.14 (-0.4, n=804) | 4.73 (-4.7, n=1684) | 2.26 (-2.2, n=1581) |
| Hvar | 1.00 (-0.3, n=1571) | 0.92 (-0.2, n=803) | 1.03 (-0.7, n=1682) | 1.34 (-1.0, n=1580) |
| Komiža | 1.84 (+1.3, n=711) | 1.28 (-0.0, n=360) | 1.68 (+0.9, n=765) | 1.12 (-0.1, n=710) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2865) | caught 61%, false 42%, 0.19 mm (n=1402) | caught 90%, false 64%, 0.21 mm (n=3064) | caught 52%, false 55%, 0.17 mm (n=3019) |
| 0-24 h | caught 36%, false 44%, 0.26 mm (n=1124) | caught 63%, false 33%, 0.23 mm (n=550) | caught 91%, false 62%, 0.31 mm (n=1150) | caught 59%, false 48%, 0.24 mm (n=1148) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=938) | caught 61%, false 50%, 0.22 mm (n=460) | caught 93%, false 61%, 0.22 mm (n=980) | caught 51%, false 56%, 0.19 mm (n=959) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=803) | caught 33%, false 70%, 0.08 mm (n=392) | caught 72%, false 82%, 0.09 mm (n=934) | caught 12%, false 92%, 0.06 mm (n=912) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.39 mm (n=7500) | caught 45%, false 35%, 0.36 mm (n=3660) | caught 79%, false 52%, 0.39 mm (n=8045) | caught 46%, false 41%, 0.38 mm (n=7905) |
| 0-24 h | caught 39%, false 29%, 0.60 mm (n=2980) | caught 48%, false 26%, 0.54 mm (n=1460) | caught 82%, false 43%, 0.54 mm (n=3050) | caught 51%, false 31%, 0.56 mm (n=3040) |
| 25-48 h | caught 17%, false 57%, 0.38 mm (n=2500) | caught 46%, false 40%, 0.33 mm (n=1220) | caught 83%, false 53%, 0.43 mm (n=2620) | caught 46%, false 46%, 0.41 mm (n=2560) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2020) | caught 14%, false 82%, 0.15 mm (n=980) | caught 56%, false 79%, 0.16 mm (n=2375) | caught 17%, false 79%, 0.11 mm (n=2305) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.7, n=1492) | 1.89 (-0.8, n=804) | 1.97 (-1.3, n=1684) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
