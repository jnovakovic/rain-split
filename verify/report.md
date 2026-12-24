# Forecast check

Updated 2026-12-24T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=4004) | 1.11 (+0.3, n=2063) | 2.07 (-1.6, n=4351) | 1.47 (-1.1, n=3966) |
| 0-24 h | 1.69 (-0.2, n=1678) | 0.99 (+0.1, n=859) | 1.86 (-1.4, n=1742) | 1.21 (-1.0, n=1634) |
| 25-48 h | 1.97 (-0.4, n=1335) | 1.04 (+0.2, n=688) | 2.10 (-1.6, n=1421) | 1.42 (-1.1, n=1291) |
| 49-72 h | 2.13 (-0.1, n=991) | 1.38 (+0.6, n=516) | 2.32 (-1.7, n=1188) | 1.92 (-1.3, n=1041) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1116) | 1.14 (+1.1, n=576) | 0.95 (-0.9, n=1212) | 1.25 (-0.9, n=1107) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.80 (-2.8, n=1116) | 1.12 (-0.1, n=576) | 4.19 (-4.2, n=1212) | 1.91 (-1.9, n=1107) |
| Hvar | 0.98 (-0.5, n=1115) | 0.88 (-0.2, n=575) | 1.07 (-0.7, n=1210) | 1.33 (-1.1, n=1106) |
| Komiža | 1.97 (+1.2, n=519) | 1.40 (+0.2, n=264) | 1.91 (+0.9, n=566) | 1.23 (-0.2, n=512) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.24 mm (n=1953) | caught 61%, false 40%, 0.28 mm (n=946) | caught 90%, false 64%, 0.31 mm (n=2120) | caught 52%, false 55%, 0.25 mm (n=2071) |
| 0-24 h | caught 36%, false 44%, 0.36 mm (n=820) | caught 63%, false 30%, 0.32 mm (n=398) | caught 91%, false 61%, 0.41 mm (n=854) | caught 59%, false 48%, 0.33 mm (n=844) |
| 25-48 h | caught 10%, false 72%, 0.22 mm (n=634) | caught 61%, false 50%, 0.33 mm (n=308) | caught 93%, false 60%, 0.32 mm (n=676) | caught 51%, false 56%, 0.27 mm (n=655) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=499) | caught 33%, false 70%, 0.13 mm (n=240) | caught 72%, false 82%, 0.14 mm (n=590) | caught 12%, false 91%, 0.09 mm (n=572) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 39%, 0.56 mm (n=5220) | caught 47%, false 35%, 0.52 mm (n=2520) | caught 83%, false 52%, 0.54 mm (n=5685) | caught 48%, false 40%, 0.53 mm (n=5535) |
| 0-24 h | caught 40%, false 29%, 0.80 mm (n=2220) | caught 49%, false 25%, 0.72 mm (n=1080) | caught 83%, false 42%, 0.70 mm (n=2310) | caught 52%, false 30%, 0.74 mm (n=2280) |
| 25-48 h | caught 18%, false 57%, 0.53 mm (n=1740) | caught 50%, false 40%, 0.47 mm (n=840) | caught 86%, false 53%, 0.60 mm (n=1860) | caught 48%, false 45%, 0.57 mm (n=1800) |
| 49-72 h | caught 8%, false 80%, 0.15 mm (n=1260) | caught 18%, false 82%, 0.23 mm (n=600) | caught 68%, false 78%, 0.23 mm (n=1515) | caught 21%, false 78%, 0.17 mm (n=1455) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.3, n=1074) | 1.76 (-0.4, n=576) | 1.80 (-1.1, n=1212) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
