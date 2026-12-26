# Forecast check

Updated 2026-12-26T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=5871) | 1.09 (-0.0, n=2999) | 2.36 (-1.9, n=6292) | 1.64 (-1.3, n=5912) |
| 0-24 h | 1.80 (-0.3, n=2297) | 1.00 (-0.2, n=1171) | 2.13 (-1.7, n=2353) | 1.34 (-1.1, n=2258) |
| 25-48 h | 2.03 (-0.5, n=1959) | 1.05 (-0.1, n=1000) | 2.39 (-2.0, n=2045) | 1.52 (-1.2, n=1915) |
| 49-72 h | 2.11 (-0.2, n=1615) | 1.27 (+0.2, n=828) | 2.61 (-2.1, n=1894) | 2.15 (-1.7, n=1739) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=1631) | 0.98 (+0.8, n=834) | 1.40 (-1.4, n=1748) | 1.59 (-1.3, n=1644) |
| Sinj | 1.89 (-1.2, n=209) | 1.53 (-0.7, n=108) | 3.24 (-3.2, n=226) | 1.67 (-0.8, n=208) |
| Makarska | 3.14 (-3.1, n=1631) | 1.16 (-0.5, n=834) | 4.78 (-4.8, n=1748) | 2.26 (-2.2, n=1644) |
| Hvar | 1.00 (-0.3, n=1630) | 0.96 (-0.3, n=833) | 1.09 (-0.8, n=1746) | 1.31 (-0.9, n=1643) |
| Komiža | 1.74 (+1.2, n=770) | 1.33 (-0.2, n=390) | 1.70 (+0.7, n=824) | 1.10 (-0.1, n=773) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=2983) | caught 61%, false 42%, 0.18 mm (n=1462) | caught 90%, false 64%, 0.20 mm (n=3192) | caught 52%, false 55%, 0.16 mm (n=3145) |
| 0-24 h | caught 36%, false 44%, 0.25 mm (n=1162) | caught 63%, false 33%, 0.23 mm (n=570) | caught 91%, false 62%, 0.29 mm (n=1194) | caught 59%, false 48%, 0.24 mm (n=1188) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=978) | caught 61%, false 50%, 0.21 mm (n=480) | caught 93%, false 61%, 0.21 mm (n=1020) | caught 51%, false 56%, 0.18 mm (n=999) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=843) | caught 33%, false 70%, 0.08 mm (n=412) | caught 72%, false 82%, 0.09 mm (n=978) | caught 12%, false 92%, 0.05 mm (n=958) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.38 mm (n=7795) | caught 45%, false 35%, 0.35 mm (n=3810) | caught 79%, false 52%, 0.37 mm (n=8365) | caught 46%, false 41%, 0.36 mm (n=8220) |
| 0-24 h | caught 39%, false 29%, 0.58 mm (n=3075) | caught 48%, false 26%, 0.52 mm (n=1510) | caught 82%, false 43%, 0.52 mm (n=3160) | caught 51%, false 31%, 0.54 mm (n=3140) |
| 25-48 h | caught 17%, false 57%, 0.36 mm (n=2600) | caught 46%, false 40%, 0.32 mm (n=1270) | caught 83%, false 53%, 0.41 mm (n=2720) | caught 46%, false 46%, 0.39 mm (n=2660) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2120) | caught 14%, false 82%, 0.14 mm (n=1030) | caught 56%, false 79%, 0.15 mm (n=2485) | caught 17%, false 79%, 0.11 mm (n=2420) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.8, n=1546) | 1.90 (-0.8, n=834) | 2.08 (-1.4, n=1748) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
