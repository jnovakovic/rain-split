# Forecast check

Updated 2026-12-25T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=4540) | 1.08 (+0.2, n=2333) | 2.22 (-1.8, n=4909) | 1.55 (-1.2, n=4526) |
| 0-24 h | 1.78 (-0.3, n=1854) | 0.98 (+0.0, n=949) | 2.00 (-1.6, n=1915) | 1.26 (-1.0, n=1814) |
| 25-48 h | 2.04 (-0.4, n=1515) | 1.02 (+0.2, n=778) | 2.27 (-1.8, n=1601) | 1.46 (-1.1, n=1471) |
| 49-72 h | 2.21 (-0.1, n=1171) | 1.30 (+0.5, n=606) | 2.47 (-1.9, n=1393) | 2.06 (-1.5, n=1241) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=1271) | 1.08 (+1.0, n=654) | 1.20 (-1.1, n=1373) | 1.36 (-1.0, n=1269) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.11 (-3.1, n=176) | 1.96 (-0.9, n=159) |
| Makarska | 3.02 (-3.0, n=1271) | 1.09 (-0.2, n=654) | 4.50 (-4.5, n=1373) | 2.10 (-2.1, n=1269) |
| Hvar | 1.01 (-0.3, n=1270) | 0.89 (-0.1, n=653) | 1.02 (-0.7, n=1371) | 1.29 (-0.9, n=1268) |
| Komiža | 1.91 (+1.2, n=566) | 1.35 (+0.1, n=288) | 1.84 (+0.9, n=616) | 1.16 (-0.2, n=561) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.20 mm (n=2263) | caught 61%, false 42%, 0.24 mm (n=1102) | caught 90%, false 64%, 0.27 mm (n=2442) | caught 52%, false 55%, 0.21 mm (n=2395) |
| 0-24 h | caught 36%, false 44%, 0.32 mm (n=922) | caught 63%, false 33%, 0.29 mm (n=450) | caught 91%, false 62%, 0.37 mm (n=954) | caught 59%, false 48%, 0.30 mm (n=948) |
| 25-48 h | caught 10%, false 73%, 0.19 mm (n=738) | caught 61%, false 50%, 0.29 mm (n=360) | caught 93%, false 61%, 0.28 mm (n=780) | caught 51%, false 56%, 0.24 mm (n=759) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=603) | caught 33%, false 70%, 0.11 mm (n=292) | caught 72%, false 82%, 0.12 mm (n=708) | caught 12%, false 92%, 0.08 mm (n=688) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.49 mm (n=5995) | caught 45%, false 35%, 0.46 mm (n=2910) | caught 79%, false 52%, 0.48 mm (n=6490) | caught 46%, false 40%, 0.47 mm (n=6345) |
| 0-24 h | caught 39%, false 29%, 0.72 mm (n=2475) | caught 48%, false 26%, 0.65 mm (n=1210) | caught 82%, false 43%, 0.64 mm (n=2560) | caught 51%, false 30%, 0.67 mm (n=2540) |
| 25-48 h | caught 17%, false 57%, 0.47 mm (n=2000) | caught 46%, false 40%, 0.41 mm (n=970) | caught 83%, false 53%, 0.53 mm (n=2120) | caught 46%, false 45%, 0.51 mm (n=2060) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1520) | caught 14%, false 82%, 0.20 mm (n=730) | caught 56%, false 78%, 0.20 mm (n=1810) | caught 17%, false 79%, 0.15 mm (n=1745) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.4, n=1216) | 1.70 (-0.5, n=654) | 1.72 (-0.9, n=1373) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
