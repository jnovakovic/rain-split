# Forecast check

Updated 2026-12-24T08:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.2, n=3560) | 1.10 (+0.4, n=1841) | 2.01 (-1.5, n=3877) | 1.47 (-1.1, n=3500) |
| 0-24 h | 1.72 (-0.2, n=1530) | 0.97 (+0.1, n=785) | 1.81 (-1.4, n=1579) | 1.24 (-1.0, n=1486) |
| 25-48 h | 2.04 (-0.4, n=1187) | 1.03 (+0.4, n=614) | 2.04 (-1.5, n=1273) | 1.45 (-1.1, n=1143) |
| 49-72 h | 2.27 (-0.0, n=843) | 1.41 (+0.9, n=442) | 2.29 (-1.6, n=1025) | 1.89 (-1.2, n=871) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.97 (+1.9, n=996) | 1.21 (+1.2, n=516) | 0.92 (-0.8, n=1084) | 1.20 (-0.8, n=981) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.47 (-2.5, n=138) | 1.67 (-0.3, n=122) |
| Makarska | 2.85 (-2.8, n=996) | 1.07 (+0.0, n=516) | 4.09 (-4.1, n=1084) | 1.90 (-1.9, n=981) |
| Hvar | 0.99 (-0.5, n=995) | 0.83 (-0.1, n=515) | 0.98 (-0.6, n=1082) | 1.37 (-1.1, n=980) |
| Komiža | 2.13 (+1.4, n=447) | 1.41 (+0.4, n=228) | 1.98 (+1.2, n=489) | 1.28 (-0.0, n=436) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.27 mm (n=1713) | caught 61%, false 40%, 0.32 mm (n=826) | caught 90%, false 64%, 0.35 mm (n=1864) | caught 52%, false 55%, 0.28 mm (n=1819) |
| 0-24 h | caught 36%, false 44%, 0.40 mm (n=740) | caught 63%, false 30%, 0.35 mm (n=358) | caught 91%, false 61%, 0.46 mm (n=766) | caught 59%, false 48%, 0.37 mm (n=764) |
| 25-48 h | caught 10%, false 72%, 0.25 mm (n=554) | caught 61%, false 50%, 0.38 mm (n=268) | caught 93%, false 60%, 0.36 mm (n=596) | caught 51%, false 56%, 0.31 mm (n=575) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=419) | caught 33%, false 70%, 0.16 mm (n=200) | caught 72%, false 82%, 0.17 mm (n=502) | caught 12%, false 91%, 0.11 mm (n=480) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.62 mm (n=4620) | caught 50%, false 35%, 0.59 mm (n=2220) | caught 87%, false 52%, 0.60 mm (n=5045) | caught 51%, false 40%, 0.60 mm (n=4905) |
| 0-24 h | caught 41%, false 29%, 0.87 mm (n=2020) | caught 51%, false 25%, 0.79 mm (n=980) | caught 85%, false 42%, 0.77 mm (n=2090) | caught 54%, false 30%, 0.80 mm (n=2080) |
| 25-48 h | caught 19%, false 57%, 0.60 mm (n=1540) | caught 54%, false 40%, 0.53 mm (n=740) | caught 90%, false 53%, 0.66 mm (n=1660) | caught 51%, false 45%, 0.64 mm (n=1600) |
| 49-72 h | caught 10%, false 80%, 0.17 mm (n=1060) | caught 25%, false 82%, 0.27 mm (n=500) | caught 82%, false 78%, 0.26 mm (n=1295) | caught 28%, false 78%, 0.19 mm (n=1225) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-0.4, n=964) | 1.77 (-0.4, n=516) | 1.80 (-1.0, n=1084) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
