# Forecast check

Updated 2026-12-23T09:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.85 (-0.3, n=2528) | 1.10 (+0.4, n=1325) | 1.81 (-1.4, n=2801) | 1.37 (-0.9, n=2426) |
| 0-24 h | 1.59 (-0.3, n=1186) | 0.95 (+0.1, n=613) | 1.65 (-1.3, n=1235) | 1.20 (-0.9, n=1142) |
| 25-48 h | 1.96 (-0.5, n=843) | 1.00 (+0.3, n=442) | 1.84 (-1.4, n=929) | 1.39 (-1.0, n=799) |
| 49-72 h | 2.30 (-0.0, n=499) | 1.59 (+1.1, n=270) | 2.08 (-1.5, n=637) | 1.75 (-0.8, n=485) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=708) | 1.30 (+1.3, n=372) | 0.91 (-0.8, n=784) | 0.94 (-0.3, n=681) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.71 (-2.7, n=100) | 1.31 (-0.7, n=85) |
| Makarska | 2.83 (-2.8, n=708) | 1.14 (+0.0, n=372) | 3.70 (-3.7, n=784) | 1.97 (-1.9, n=681) |
| Hvar | 0.91 (-0.3, n=707) | 0.79 (+0.1, n=371) | 0.79 (-0.5, n=782) | 1.27 (-0.9, n=680) |
| Komiža | 1.77 (+1.1, n=315) | 1.25 (+0.2, n=162) | 1.60 (+0.9, n=351) | 1.23 (-0.1, n=299) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.41 mm (n=1137) | caught 61%, false 40%, 0.49 mm (n=538) | caught 90%, false 64%, 0.51 mm (n=1264) | caught 52%, false 55%, 0.42 mm (n=1219) |
| 0-24 h | caught 36%, false 44%, 0.54 mm (n=548) | caught 63%, false 30%, 0.48 mm (n=262) | caught 91%, false 61%, 0.61 mm (n=574) | caught 59%, false 48%, 0.49 mm (n=572) |
| 25-48 h | caught 10%, false 72%, 0.39 mm (n=362) | caught 61%, false 50%, 0.60 mm (n=172) | caught 93%, false 60%, 0.53 mm (n=404) | caught 51%, false 56%, 0.47 mm (n=383) |
| 49-72 h | caught 11%, false 60%, 0.11 mm (n=227) | caught 33%, false 70%, 0.31 mm (n=104) | caught 72%, false 82%, 0.30 mm (n=286) | caught 12%, false 91%, 0.20 mm (n=264) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.90 mm (n=3180) | caught 50%, false 35%, 0.87 mm (n=1500) | caught 87%, false 52%, 0.86 mm (n=3545) | caught 51%, false 40%, 0.86 mm (n=3405) |
| 0-24 h | caught 41%, false 29%, 1.15 mm (n=1540) | caught 51%, false 25%, 1.05 mm (n=740) | caught 85%, false 42%, 1.00 mm (n=1610) | caught 54%, false 30%, 1.04 mm (n=1600) |
| 25-48 h | caught 19%, false 57%, 0.87 mm (n=1060) | caught 54%, false 40%, 0.78 mm (n=500) | caught 90%, false 53%, 0.93 mm (n=1180) | caught 51%, false 45%, 0.91 mm (n=1120) |
| 49-72 h | caught 10%, false 80%, 0.31 mm (n=580) | caught 25%, false 82%, 0.52 mm (n=260) | caught 82%, false 78%, 0.45 mm (n=755) | caught 28%, false 78%, 0.34 mm (n=685) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.0, n=700) | 1.73 (-0.1, n=372) | 1.83 (-1.1, n=784) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
