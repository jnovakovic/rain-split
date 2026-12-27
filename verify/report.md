# Forecast check

Updated 2026-12-27T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=6980) | 1.14 (+0.1, n=3551) | 2.47 (-2.0, n=7469) | 1.61 (-1.2, n=7058) |
| 0-24 h | 1.95 (-0.2, n=2670) | 1.06 (-0.1, n=1355) | 2.24 (-1.8, n=2744) | 1.32 (-1.0, n=2626) |
| 25-48 h | 2.12 (-0.3, n=2327) | 1.11 (+0.0, n=1184) | 2.51 (-2.1, n=2413) | 1.47 (-1.1, n=2283) |
| 49-72 h | 2.21 (-0.0, n=1983) | 1.29 (+0.2, n=1012) | 2.71 (-2.2, n=2312) | 2.11 (-1.6, n=2149) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=1944) | 0.97 (+0.8, n=990) | 1.59 (-1.6, n=2079) | 1.53 (-1.2, n=1968) |
| Sinj | 2.14 (-1.1, n=246) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=265) | 1.92 (-0.6, n=245) |
| Makarska | 3.14 (-3.1, n=1944) | 1.26 (-0.4, n=990) | 4.92 (-4.9, n=2079) | 2.20 (-2.2, n=1968) |
| Hvar | 1.03 (-0.1, n=1943) | 1.02 (-0.1, n=989) | 1.12 (-0.6, n=2077) | 1.28 (-0.8, n=1967) |
| Komiža | 1.90 (+1.4, n=903) | 1.34 (-0.1, n=456) | 1.79 (+0.7, n=969) | 1.14 (-0.0, n=910) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3609) | caught 61%, false 42%, 0.15 mm (n=1774) | caught 90%, false 64%, 0.17 mm (n=3854) | caught 52%, false 55%, 0.14 mm (n=3793) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1372) | caught 63%, false 33%, 0.19 mm (n=674) | caught 91%, false 62%, 0.25 mm (n=1412) | caught 59%, false 48%, 0.20 mm (n=1396) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1186) | caught 61%, false 50%, 0.18 mm (n=584) | caught 93%, false 61%, 0.18 mm (n=1228) | caught 51%, false 56%, 0.15 mm (n=1207) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1051) | caught 33%, false 70%, 0.06 mm (n=516) | caught 72%, false 82%, 0.07 mm (n=1214) | caught 12%, false 92%, 0.04 mm (n=1190) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.31 mm (n=9360) | caught 45%, false 35%, 0.29 mm (n=4590) | caught 79%, false 52%, 0.31 mm (n=10020) | caught 46%, false 41%, 0.30 mm (n=9840) |
| 0-24 h | caught 39%, false 29%, 0.50 mm (n=3600) | caught 48%, false 26%, 0.45 mm (n=1770) | caught 82%, false 43%, 0.44 mm (n=3705) | caught 51%, false 31%, 0.46 mm (n=3660) |
| 25-48 h | caught 17%, false 57%, 0.30 mm (n=3120) | caught 46%, false 40%, 0.26 mm (n=1530) | caught 83%, false 53%, 0.35 mm (n=3240) | caught 46%, false 46%, 0.33 mm (n=3180) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2640) | caught 14%, false 82%, 0.11 mm (n=1290) | caught 56%, false 79%, 0.12 mm (n=3075) | caught 17%, false 79%, 0.09 mm (n=3000) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.04 (-0.9, n=1833) | 1.89 (-1.0, n=990) | 1.97 (-1.4, n=2079) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
