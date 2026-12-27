# Forecast check

Updated 2026-12-27T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=7100) | 1.14 (+0.1, n=3611) | 2.47 (-2.0, n=7579) | 1.60 (-1.2, n=7188) |
| 0-24 h | 1.96 (-0.2, n=2710) | 1.06 (-0.0, n=1375) | 2.24 (-1.8, n=2774) | 1.32 (-1.0, n=2666) |
| 25-48 h | 2.13 (-0.2, n=2367) | 1.11 (+0.1, n=1204) | 2.50 (-2.0, n=2453) | 1.46 (-1.1, n=2323) |
| 49-72 h | 2.22 (-0.0, n=2023) | 1.28 (+0.3, n=1032) | 2.70 (-2.2, n=2352) | 2.09 (-1.6, n=2199) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.1, n=1980) | 0.97 (+0.8, n=1008) | 1.59 (-1.5, n=2112) | 1.52 (-1.2, n=2007) |
| Sinj | 2.14 (-1.1, n=246) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=265) | 1.92 (-0.6, n=245) |
| Makarska | 3.12 (-3.1, n=1980) | 1.25 (-0.3, n=1008) | 4.89 (-4.9, n=2112) | 2.18 (-2.2, n=2007) |
| Hvar | 1.06 (-0.1, n=1979) | 1.03 (-0.1, n=1007) | 1.12 (-0.6, n=2110) | 1.27 (-0.8, n=2006) |
| Komiža | 1.92 (+1.4, n=915) | 1.33 (-0.1, n=462) | 1.79 (+0.7, n=980) | 1.13 (-0.0, n=923) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3681) | caught 61%, false 42%, 0.15 mm (n=1810) | caught 90%, false 64%, 0.17 mm (n=3920) | caught 52%, false 55%, 0.13 mm (n=3871) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1396) | caught 63%, false 33%, 0.19 mm (n=686) | caught 91%, false 62%, 0.25 mm (n=1430) | caught 59%, false 48%, 0.20 mm (n=1420) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1210) | caught 61%, false 50%, 0.17 mm (n=596) | caught 93%, false 61%, 0.17 mm (n=1252) | caught 51%, false 56%, 0.15 mm (n=1231) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1075) | caught 33%, false 70%, 0.06 mm (n=528) | caught 72%, false 82%, 0.07 mm (n=1238) | caught 12%, false 92%, 0.04 mm (n=1220) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.31 mm (n=9540) | caught 45%, false 35%, 0.29 mm (n=4680) | caught 79%, false 52%, 0.31 mm (n=10185) | caught 46%, false 41%, 0.30 mm (n=10035) |
| 0-24 h | caught 39%, false 29%, 0.49 mm (n=3660) | caught 48%, false 26%, 0.44 mm (n=1800) | caught 82%, false 43%, 0.44 mm (n=3750) | caught 51%, false 31%, 0.45 mm (n=3720) |
| 25-48 h | caught 17%, false 57%, 0.30 mm (n=3180) | caught 46%, false 40%, 0.26 mm (n=1560) | caught 83%, false 53%, 0.34 mm (n=3300) | caught 46%, false 46%, 0.32 mm (n=3240) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2700) | caught 14%, false 82%, 0.11 mm (n=1320) | caught 56%, false 79%, 0.12 mm (n=3135) | caught 17%, false 79%, 0.08 mm (n=3075) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-0.9, n=1866) | 1.87 (-1.0, n=1008) | 1.95 (-1.4, n=2112) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
