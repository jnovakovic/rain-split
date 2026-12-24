# Forecast check

Updated 2026-12-24T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.91 (-0.3, n=4184) | 1.09 (+0.2, n=2153) | 2.12 (-1.7, n=4549) | 1.49 (-1.1, n=4149) |
| 0-24 h | 1.71 (-0.2, n=1738) | 0.99 (+0.0, n=889) | 1.90 (-1.5, n=1808) | 1.22 (-1.0, n=1694) |
| 25-48 h | 1.98 (-0.5, n=1395) | 1.03 (+0.2, n=718) | 2.16 (-1.7, n=1481) | 1.43 (-1.1, n=1351) |
| 49-72 h | 2.14 (-0.2, n=1051) | 1.35 (+0.5, n=546) | 2.40 (-1.8, n=1260) | 1.99 (-1.4, n=1104) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1164) | 1.11 (+1.1, n=600) | 1.02 (-1.0, n=1265) | 1.29 (-0.9, n=1156) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.82 (-2.8, n=164) | 1.83 (-0.7, n=146) |
| Makarska | 2.88 (-2.9, n=1164) | 1.12 (-0.2, n=600) | 4.31 (-4.3, n=1265) | 1.99 (-2.0, n=1156) |
| Hvar | 0.96 (-0.5, n=1163) | 0.87 (-0.2, n=599) | 1.05 (-0.7, n=1263) | 1.31 (-1.0, n=1155) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=592) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.23 mm (n=2049) | caught 61%, false 42%, 0.27 mm (n=994) | caught 90%, false 64%, 0.29 mm (n=2226) | caught 52%, false 55%, 0.24 mm (n=2169) |
| 0-24 h | caught 36%, false 44%, 0.35 mm (n=852) | caught 63%, false 33%, 0.31 mm (n=414) | caught 91%, false 62%, 0.39 mm (n=890) | caught 59%, false 48%, 0.32 mm (n=876) |
| 25-48 h | caught 10%, false 73%, 0.21 mm (n=666) | caught 61%, false 50%, 0.32 mm (n=324) | caught 93%, false 61%, 0.31 mm (n=708) | caught 51%, false 56%, 0.26 mm (n=687) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=531) | caught 33%, false 70%, 0.13 mm (n=256) | caught 72%, false 82%, 0.14 mm (n=628) | caught 12%, false 92%, 0.09 mm (n=606) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.54 mm (n=5460) | caught 45%, false 35%, 0.51 mm (n=2640) | caught 80%, false 52%, 0.52 mm (n=5950) | caught 46%, false 40%, 0.52 mm (n=5780) |
| 0-24 h | caught 39%, false 29%, 0.78 mm (n=2300) | caught 48%, false 26%, 0.70 mm (n=1120) | caught 83%, false 43%, 0.68 mm (n=2400) | caught 51%, false 30%, 0.72 mm (n=2360) |
| 25-48 h | caught 17%, false 57%, 0.52 mm (n=1820) | caught 46%, false 40%, 0.46 mm (n=880) | caught 83%, false 53%, 0.58 mm (n=1940) | caught 46%, false 45%, 0.56 mm (n=1880) |
| 49-72 h | caught 6%, false 80%, 0.15 mm (n=1340) | caught 14%, false 82%, 0.23 mm (n=640) | caught 56%, false 78%, 0.23 mm (n=1610) | caught 17%, false 78%, 0.17 mm (n=1540) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.3, n=1118) | 1.75 (-0.5, n=600) | 1.79 (-1.1, n=1265) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
