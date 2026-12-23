# Forecast check

Updated 2026-12-23T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.84 (-0.3, n=2476) | 1.09 (+0.4, n=1301) | 1.81 (-1.4, n=2757) | 1.37 (-0.9, n=2378) |
| 0-24 h | 1.58 (-0.3, n=1166) | 0.95 (+0.1, n=605) | 1.64 (-1.3, n=1227) | 1.20 (-0.9, n=1126) |
| 25-48 h | 1.95 (-0.5, n=827) | 0.99 (+0.3, n=434) | 1.84 (-1.4, n=913) | 1.39 (-1.0, n=783) |
| 49-72 h | 2.30 (-0.0, n=483) | 1.59 (+1.1, n=262) | 2.08 (-1.5, n=617) | 1.76 (-0.8, n=469) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=695) | 1.30 (+1.3, n=366) | 0.91 (-0.8, n=773) | 0.94 (-0.3, n=669) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.71 (-2.7, n=100) | 1.31 (-0.7, n=85) |
| Makarska | 2.83 (-2.8, n=695) | 1.14 (+0.0, n=366) | 3.70 (-3.7, n=773) | 1.97 (-1.9, n=669) |
| Hvar | 0.91 (-0.3, n=694) | 0.80 (+0.1, n=365) | 0.79 (-0.5, n=771) | 1.28 (-0.9, n=668) |
| Komiža | 1.69 (+1.0, n=302) | 1.19 (+0.1, n=156) | 1.54 (+0.8, n=340) | 1.22 (-0.1, n=287) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.41 mm (n=1111) | caught 61%, false 40%, 0.50 mm (n=526) | caught 90%, false 64%, 0.52 mm (n=1242) | caught 52%, false 55%, 0.43 mm (n=1195) |
| 0-24 h | caught 36%, false 44%, 0.55 mm (n=538) | caught 63%, false 30%, 0.49 mm (n=258) | caught 91%, false 61%, 0.61 mm (n=570) | caught 59%, false 48%, 0.50 mm (n=564) |
| 25-48 h | caught 10%, false 72%, 0.39 mm (n=354) | caught 61%, false 50%, 0.61 mm (n=168) | caught 93%, false 60%, 0.54 mm (n=396) | caught 51%, false 56%, 0.48 mm (n=375) |
| 49-72 h | caught 11%, false 60%, 0.11 mm (n=219) | caught 33%, false 70%, 0.32 mm (n=100) | caught 72%, false 82%, 0.31 mm (n=276) | caught 12%, false 91%, 0.20 mm (n=256) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.92 mm (n=3115) | caught 50%, false 35%, 0.88 mm (n=1470) | caught 87%, false 52%, 0.87 mm (n=3490) | caught 51%, false 40%, 0.87 mm (n=3345) |
| 0-24 h | caught 41%, false 29%, 1.16 mm (n=1515) | caught 51%, false 25%, 1.06 mm (n=730) | caught 85%, false 42%, 1.01 mm (n=1600) | caught 54%, false 30%, 1.05 mm (n=1580) |
| 25-48 h | caught 19%, false 57%, 0.88 mm (n=1040) | caught 54%, false 40%, 0.80 mm (n=490) | caught 90%, false 53%, 0.94 mm (n=1160) | caught 51%, false 45%, 0.93 mm (n=1100) |
| 49-72 h | caught 10%, false 80%, 0.32 mm (n=560) | caught 25%, false 82%, 0.54 mm (n=250) | caught 82%, false 78%, 0.47 mm (n=730) | caught 28%, false 77%, 0.35 mm (n=665) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.0, n=688) | 1.73 (-0.1, n=366) | 1.84 (-1.1, n=773) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
