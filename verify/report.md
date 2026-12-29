# Forecast check

Updated 2026-12-29T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.0, n=9164) | 1.18 (+0.1, n=4643) | 2.47 (-1.9, n=9731) | 1.60 (-1.2, n=9336) |
| 0-24 h | 2.02 (-0.1, n=3398) | 1.10 (+0.0, n=1719) | 2.28 (-1.7, n=3462) | 1.31 (-0.9, n=3354) |
| 25-48 h | 2.13 (-0.1, n=3055) | 1.16 (+0.1, n=1548) | 2.49 (-1.9, n=3141) | 1.44 (-1.0, n=3011) |
| 49-72 h | 2.22 (+0.1, n=2711) | 1.29 (+0.3, n=1376) | 2.66 (-2.1, n=3128) | 2.09 (-1.6, n=2971) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=2556) | 0.94 (+0.6, n=1296) | 1.69 (-1.6, n=2712) | 1.61 (-1.4, n=2607) |
| Sinj | 2.33 (-0.8, n=318) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=341) | 2.18 (-0.4, n=319) |
| Makarska | 3.00 (-3.0, n=2556) | 1.31 (-0.1, n=1296) | 4.60 (-4.6, n=2712) | 2.07 (-2.0, n=2607) |
| Hvar | 1.11 (+0.0, n=2555) | 1.08 (+0.0, n=1295) | 1.23 (-0.5, n=2710) | 1.26 (-0.8, n=2606) |
| Komiža | 2.06 (+1.6, n=1179) | 1.37 (+0.0, n=594) | 1.96 (+0.8, n=1256) | 1.16 (-0.0, n=1197) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4833) | caught 61%, false 42%, 0.11 mm (n=2386) | caught 90%, false 64%, 0.13 mm (n=5120) | caught 52%, false 55%, 0.10 mm (n=5071) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1780) | caught 63%, false 33%, 0.15 mm (n=878) | caught 91%, false 62%, 0.19 mm (n=1814) | caught 59%, false 48%, 0.16 mm (n=1804) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1594) | caught 61%, false 50%, 0.13 mm (n=788) | caught 93%, false 61%, 0.13 mm (n=1636) | caught 51%, false 56%, 0.11 mm (n=1615) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1459) | caught 33%, false 70%, 0.04 mm (n=720) | caught 72%, false 82%, 0.05 mm (n=1670) | caught 12%, false 92%, 0.03 mm (n=1652) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12420) | caught 44%, false 35%, 0.22 mm (n=6120) | caught 78%, false 52%, 0.24 mm (n=13185) | caught 45%, false 41%, 0.23 mm (n=13035) |
| 0-24 h | caught 38%, false 29%, 0.39 mm (n=4620) | caught 48%, false 26%, 0.35 mm (n=2280) | caught 81%, false 43%, 0.35 mm (n=4710) | caught 50%, false 31%, 0.36 mm (n=4680) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4140) | caught 45%, false 40%, 0.20 mm (n=2040) | caught 81%, false 53%, 0.26 mm (n=4260) | caught 45%, false 46%, 0.25 mm (n=4200) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3660) | caught 12%, false 82%, 0.08 mm (n=1800) | caught 52%, false 79%, 0.09 mm (n=4215) | caught 16%, false 79%, 0.06 mm (n=4155) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.9, n=2394) | 1.82 (-1.1, n=1296) | 1.81 (-1.3, n=2712) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
