# Forecast check

Updated 2026-12-28T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.02 (-0.1, n=8012) | 1.15 (+0.0, n=4067) | 2.49 (-2.0, n=8545) | 1.62 (-1.2, n=8132) |
| 0-24 h | 1.92 (-0.2, n=3014) | 1.07 (-0.1, n=1527) | 2.27 (-1.8, n=3088) | 1.33 (-1.0, n=2970) |
| 25-48 h | 2.05 (-0.2, n=2671) | 1.13 (+0.0, n=1356) | 2.53 (-2.1, n=2757) | 1.44 (-1.0, n=2627) |
| 49-72 h | 2.11 (+0.0, n=2327) | 1.28 (+0.2, n=1184) | 2.71 (-2.2, n=2700) | 2.14 (-1.6, n=2535) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.10 (+2.1, n=2232) | 0.94 (+0.6, n=1134) | 1.64 (-1.6, n=2379) | 1.65 (-1.4, n=2268) |
| Sinj | 2.15 (-1.2, n=282) | 1.83 (-0.6, n=144) | 3.55 (-3.5, n=303) | 1.97 (-0.8, n=282) |
| Makarska | 2.91 (-2.9, n=2232) | 1.30 (-0.2, n=1134) | 4.82 (-4.8, n=2379) | 2.10 (-2.0, n=2268) |
| Hvar | 1.06 (-0.1, n=2231) | 1.04 (-0.1, n=1133) | 1.19 (-0.7, n=2377) | 1.29 (-0.8, n=2267) |
| Komiža | 1.93 (+1.4, n=1035) | 1.33 (-0.1, n=522) | 1.83 (+0.7, n=1107) | 1.14 (-0.1, n=1047) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4185) | caught 61%, false 42%, 0.13 mm (n=2062) | caught 90%, false 64%, 0.15 mm (n=4454) | caught 52%, false 55%, 0.12 mm (n=4393) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1564) | caught 63%, false 33%, 0.17 mm (n=770) | caught 91%, false 62%, 0.22 mm (n=1604) | caught 59%, false 48%, 0.18 mm (n=1588) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1378) | caught 61%, false 50%, 0.15 mm (n=680) | caught 93%, false 61%, 0.15 mm (n=1420) | caught 51%, false 56%, 0.13 mm (n=1399) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1243) | caught 33%, false 70%, 0.05 mm (n=612) | caught 72%, false 82%, 0.06 mm (n=1430) | caught 12%, false 92%, 0.04 mm (n=1406) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.27 mm (n=10800) | caught 44%, false 35%, 0.25 mm (n=5310) | caught 78%, false 52%, 0.27 mm (n=11520) | caught 45%, false 41%, 0.26 mm (n=11340) |
| 0-24 h | caught 38%, false 29%, 0.44 mm (n=4080) | caught 48%, false 26%, 0.39 mm (n=2010) | caught 81%, false 43%, 0.39 mm (n=4185) | caught 50%, false 31%, 0.41 mm (n=4140) |
| 25-48 h | caught 17%, false 57%, 0.26 mm (n=3600) | caught 45%, false 40%, 0.23 mm (n=1770) | caught 81%, false 53%, 0.30 mm (n=3720) | caught 45%, false 46%, 0.29 mm (n=3660) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=3120) | caught 12%, false 82%, 0.10 mm (n=1530) | caught 52%, false 79%, 0.10 mm (n=3615) | caught 16%, false 79%, 0.07 mm (n=3540) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.03 (-1.0, n=2097) | 1.89 (-1.0, n=1134) | 1.91 (-1.4, n=2379) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
