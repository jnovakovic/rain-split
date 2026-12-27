# Forecast check

Updated 2026-12-27T08:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=6656) | 1.12 (+0.1, n=3389) | 2.47 (-2.0, n=7105) | 1.62 (-1.2, n=6722) |
| 0-24 h | 1.94 (-0.2, n=2562) | 1.03 (-0.0, n=1301) | 2.23 (-1.8, n=2611) | 1.33 (-1.0, n=2518) |
| 25-48 h | 2.13 (-0.3, n=2219) | 1.09 (+0.1, n=1130) | 2.51 (-2.0, n=2305) | 1.49 (-1.1, n=2175) |
| 49-72 h | 2.23 (-0.0, n=1875) | 1.27 (+0.3, n=958) | 2.72 (-2.2, n=2189) | 2.14 (-1.6, n=2029) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=1860) | 0.95 (+0.7, n=948) | 1.60 (-1.6, n=1984) | 1.57 (-1.3, n=1881) |
| Sinj | 2.09 (-1.0, n=234) | 1.73 (-0.4, n=120) | 3.33 (-3.3, n=252) | 1.87 (-0.5, n=233) |
| Makarska | 3.15 (-3.1, n=1860) | 1.20 (-0.3, n=948) | 4.92 (-4.9, n=1984) | 2.20 (-2.2, n=1881) |
| Hvar | 1.03 (-0.2, n=1859) | 1.04 (-0.1, n=947) | 1.10 (-0.6, n=1982) | 1.28 (-0.9, n=1880) |
| Komiža | 1.95 (+1.4, n=843) | 1.34 (-0.1, n=426) | 1.75 (+0.8, n=903) | 1.16 (-0.0, n=847) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3441) | caught 61%, false 42%, 0.16 mm (n=1690) | caught 90%, false 64%, 0.18 mm (n=3664) | caught 52%, false 55%, 0.14 mm (n=3619) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1316) | caught 63%, false 33%, 0.20 mm (n=646) | caught 91%, false 62%, 0.26 mm (n=1342) | caught 59%, false 48%, 0.21 mm (n=1340) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1130) | caught 61%, false 50%, 0.19 mm (n=556) | caught 93%, false 61%, 0.19 mm (n=1172) | caught 51%, false 56%, 0.16 mm (n=1151) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=995) | caught 33%, false 70%, 0.07 mm (n=488) | caught 72%, false 82%, 0.07 mm (n=1150) | caught 12%, false 92%, 0.05 mm (n=1128) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.33 mm (n=8940) | caught 45%, false 35%, 0.30 mm (n=4380) | caught 79%, false 52%, 0.33 mm (n=9545) | caught 46%, false 41%, 0.32 mm (n=9405) |
| 0-24 h | caught 39%, false 29%, 0.52 mm (n=3460) | caught 48%, false 26%, 0.46 mm (n=1700) | caught 82%, false 43%, 0.46 mm (n=3530) | caught 51%, false 31%, 0.48 mm (n=3520) |
| 25-48 h | caught 17%, false 57%, 0.32 mm (n=2980) | caught 46%, false 40%, 0.27 mm (n=1460) | caught 83%, false 53%, 0.36 mm (n=3100) | caught 46%, false 46%, 0.34 mm (n=3040) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2500) | caught 14%, false 82%, 0.12 mm (n=1220) | caught 56%, false 79%, 0.13 mm (n=2915) | caught 17%, false 79%, 0.09 mm (n=2845) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.10 (-0.9, n=1756) | 1.94 (-1.0, n=948) | 2.03 (-1.4, n=1984) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
