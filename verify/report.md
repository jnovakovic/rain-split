# Forecast check

Updated 2026-12-31T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.14 (-0.1, n=11147) | 1.18 (+0.2, n=5645) | 2.38 (-1.8, n=11827) | 1.58 (-1.1, n=11419) |
| 0-24 h | 2.05 (-0.1, n=4066) | 1.12 (+0.1, n=2053) | 2.25 (-1.7, n=4134) | 1.30 (-0.9, n=4022) |
| 25-48 h | 2.15 (-0.1, n=3723) | 1.16 (+0.2, n=1882) | 2.39 (-1.8, n=3809) | 1.42 (-1.0, n=3679) |
| 49-72 h | 2.23 (+0.0, n=3358) | 1.26 (+0.3, n=1710) | 2.50 (-1.9, n=3884) | 2.04 (-1.5, n=3718) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.28 (+2.3, n=3114) | 0.98 (+0.7, n=1578) | 1.60 (-1.5, n=3301) | 1.48 (-1.2, n=3194) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.11 (-3.1, n=3114) | 1.35 (-0.0, n=1578) | 4.46 (-4.5, n=3301) | 2.11 (-2.0, n=3194) |
| Hvar | 1.10 (-0.1, n=3101) | 1.01 (+0.0, n=1571) | 1.21 (-0.5, n=3287) | 1.27 (-0.8, n=3180) |
| Komiža | 1.90 (+1.5, n=1429) | 1.29 (-0.1, n=720) | 1.80 (+0.7, n=1521) | 1.10 (-0.0, n=1458) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 62%, 0.08 mm (n=5961) | caught 61%, false 48%, 0.09 mm (n=2950) | caught 90%, false 74%, 0.12 mm (n=6298) | caught 51%, false 62%, 0.09 mm (n=6245) |
| 0-24 h | caught 37%, false 48%, 0.14 mm (n=2156) | caught 63%, false 35%, 0.12 mm (n=1066) | caught 91%, false 68%, 0.18 mm (n=2192) | caught 57%, false 50%, 0.13 mm (n=2180) |
| 25-48 h | caught 11%, false 79%, 0.07 mm (n=1970) | caught 63%, false 56%, 0.11 mm (n=976) | caught 93%, false 71%, 0.13 mm (n=2012) | caught 49%, false 61%, 0.09 mm (n=1991) |
| 49-72 h | caught 17%, false 88%, 0.02 mm (n=1835) | caught 36%, false 80%, 0.04 mm (n=908) | caught 76%, false 90%, 0.07 mm (n=2094) | caught 14%, false 95%, 0.03 mm (n=2074) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 46%, 0.20 mm (n=15240) | caught 38%, false 40%, 0.18 mm (n=7530) | caught 74%, false 59%, 0.21 mm (n=16130) | caught 42%, false 50%, 0.20 mm (n=15970) |
| 0-24 h | caught 36%, false 32%, 0.33 mm (n=5560) | caught 44%, false 27%, 0.29 mm (n=2750) | caught 78%, false 48%, 0.30 mm (n=5655) | caught 48%, false 36%, 0.31 mm (n=5620) |
| 25-48 h | caught 17%, false 62%, 0.19 mm (n=5080) | caught 38%, false 46%, 0.17 mm (n=2510) | caught 76%, false 59%, 0.23 mm (n=5200) | caught 42%, false 52%, 0.21 mm (n=5140) |
| 49-72 h | caught 12%, false 76%, 0.05 mm (n=4600) | caught 10%, false 84%, 0.07 mm (n=2270) | caught 51%, false 82%, 0.09 mm (n=5275) | caught 21%, false 80%, 0.06 mm (n=5210) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2911) | 1.80 (-0.9, n=1578) | 1.83 (-1.3, n=3301) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
