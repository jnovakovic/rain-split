# Forecast check

Updated 2026-12-31T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.16 (-0.1, n=10943) | 1.18 (+0.2, n=5543) | 2.39 (-1.8, n=11605) | 1.58 (-1.1, n=11209) |
| 0-24 h | 2.07 (-0.1, n=3998) | 1.13 (+0.1, n=2019) | 2.26 (-1.7, n=4059) | 1.31 (-0.9, n=3954) |
| 25-48 h | 2.17 (-0.1, n=3655) | 1.16 (+0.2, n=1848) | 2.41 (-1.8, n=3741) | 1.42 (-1.0, n=3611) |
| 49-72 h | 2.25 (+0.1, n=3290) | 1.27 (+0.3, n=1676) | 2.52 (-1.9, n=3805) | 2.04 (-1.5, n=3644) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.30 (+2.3, n=3054) | 0.98 (+0.7, n=1548) | 1.62 (-1.5, n=3237) | 1.49 (-1.2, n=3132) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.37 (-2.4, n=405) | 2.35 (+0.1, n=381) |
| Makarska | 3.15 (-3.1, n=3054) | 1.36 (-0.0, n=1548) | 4.48 (-4.5, n=3237) | 2.11 (-2.0, n=3132) |
| Hvar | 1.11 (-0.1, n=3041) | 1.02 (+0.0, n=1541) | 1.22 (-0.5, n=3223) | 1.29 (-0.9, n=3118) |
| Komiža | 1.91 (+1.5, n=1417) | 1.29 (-0.1, n=714) | 1.82 (+0.7, n=1503) | 1.10 (-0.0, n=1446) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 58%, 0.08 mm (n=5841) | caught 61%, false 48%, 0.09 mm (n=2890) | caught 90%, false 72%, 0.12 mm (n=6170) | caught 52%, false 59%, 0.09 mm (n=6121) |
| 0-24 h | caught 36%, false 46%, 0.14 mm (n=2116) | caught 63%, false 36%, 0.12 mm (n=1046) | caught 91%, false 66%, 0.17 mm (n=2150) | caught 59%, false 48%, 0.13 mm (n=2140) |
| 25-48 h | caught 10%, false 78%, 0.07 mm (n=1930) | caught 61%, false 56%, 0.11 mm (n=956) | caught 93%, false 69%, 0.12 mm (n=1972) | caught 51%, false 57%, 0.09 mm (n=1951) |
| 49-72 h | caught 11%, false 89%, 0.02 mm (n=1795) | caught 33%, false 83%, 0.04 mm (n=888) | caught 72%, false 90%, 0.06 mm (n=2048) | caught 12%, false 96%, 0.03 mm (n=2030) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 44%, 0.20 mm (n=14940) | caught 39%, false 39%, 0.18 mm (n=7380) | caught 74%, false 58%, 0.21 mm (n=15810) | caught 42%, false 48%, 0.20 mm (n=15660) |
| 0-24 h | caught 36%, false 31%, 0.33 mm (n=5460) | caught 44%, false 27%, 0.29 mm (n=2700) | caught 79%, false 46%, 0.30 mm (n=5550) | caught 48%, false 34%, 0.31 mm (n=5520) |
| 25-48 h | caught 16%, false 61%, 0.19 mm (n=4980) | caught 39%, false 44%, 0.17 mm (n=2460) | caught 76%, false 57%, 0.23 mm (n=5100) | caught 41%, false 51%, 0.21 mm (n=5040) |
| 49-72 h | caught 7%, false 82%, 0.05 mm (n=4500) | caught 11%, false 84%, 0.07 mm (n=2220) | caught 49%, false 82%, 0.09 mm (n=5160) | caught 19%, false 82%, 0.06 mm (n=5100) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2856) | 1.78 (-0.9, n=1548) | 1.81 (-1.2, n=3237) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
