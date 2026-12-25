# Forecast check

Updated 2026-12-25T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.3, n=4640) | 1.07 (+0.2, n=2381) | 2.22 (-1.8, n=5029) | 1.55 (-1.2, n=4622) |
| 0-24 h | 1.78 (-0.3, n=1890) | 0.97 (+0.0, n=965) | 2.01 (-1.6, n=1963) | 1.27 (-1.0, n=1846) |
| 25-48 h | 2.04 (-0.4, n=1547) | 1.02 (+0.2, n=794) | 2.26 (-1.8, n=1633) | 1.46 (-1.1, n=1503) |
| 49-72 h | 2.19 (-0.1, n=1203) | 1.28 (+0.5, n=622) | 2.45 (-1.9, n=1433) | 2.06 (-1.5, n=1273) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=1296) | 1.07 (+1.0, n=666) | 1.21 (-1.1, n=1404) | 1.38 (-1.1, n=1293) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.13 (-3.1, n=177) | 1.96 (-0.9, n=159) |
| Makarska | 3.05 (-3.0, n=1296) | 1.09 (-0.2, n=666) | 4.52 (-4.5, n=1404) | 2.12 (-2.1, n=1293) |
| Hvar | 0.99 (-0.3, n=1295) | 0.88 (-0.1, n=665) | 1.01 (-0.7, n=1402) | 1.28 (-0.9, n=1292) |
| Komiža | 1.85 (+1.2, n=591) | 1.33 (+0.1, n=300) | 1.78 (+0.9, n=642) | 1.14 (-0.2, n=585) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.20 mm (n=2313) | caught 61%, false 42%, 0.23 mm (n=1126) | caught 90%, false 64%, 0.26 mm (n=2504) | caught 52%, false 55%, 0.21 mm (n=2443) |
| 0-24 h | caught 36%, false 44%, 0.31 mm (n=940) | caught 63%, false 33%, 0.28 mm (n=458) | caught 91%, false 62%, 0.36 mm (n=980) | caught 59%, false 48%, 0.29 mm (n=964) |
| 25-48 h | caught 10%, false 73%, 0.19 mm (n=754) | caught 61%, false 50%, 0.28 mm (n=368) | caught 93%, false 61%, 0.27 mm (n=796) | caught 51%, false 56%, 0.23 mm (n=775) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=619) | caught 33%, false 70%, 0.11 mm (n=300) | caught 72%, false 82%, 0.12 mm (n=728) | caught 12%, false 92%, 0.07 mm (n=704) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.48 mm (n=6120) | caught 45%, false 35%, 0.45 mm (n=2970) | caught 79%, false 52%, 0.47 mm (n=6645) | caught 46%, false 40%, 0.46 mm (n=6465) |
| 0-24 h | caught 39%, false 29%, 0.71 mm (n=2520) | caught 48%, false 26%, 0.64 mm (n=1230) | caught 82%, false 43%, 0.62 mm (n=2625) | caught 51%, false 30%, 0.65 mm (n=2580) |
| 25-48 h | caught 17%, false 57%, 0.46 mm (n=2040) | caught 46%, false 40%, 0.41 mm (n=990) | caught 83%, false 53%, 0.52 mm (n=2160) | caught 46%, false 45%, 0.50 mm (n=2100) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1560) | caught 14%, false 82%, 0.19 mm (n=750) | caught 56%, false 78%, 0.20 mm (n=1860) | caught 17%, false 79%, 0.15 mm (n=1785) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.4, n=1239) | 1.72 (-0.5, n=666) | 1.72 (-0.9, n=1404) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
