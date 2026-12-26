# Forecast check

Updated 2026-12-26T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=5252) | 1.06 (+0.1, n=2687) | 2.26 (-1.8, n=5658) | 1.58 (-1.2, n=5262) |
| 0-24 h | 1.78 (-0.3, n=2094) | 0.97 (-0.1, n=1067) | 2.04 (-1.6, n=2161) | 1.30 (-1.0, n=2050) |
| 25-48 h | 2.02 (-0.5, n=1751) | 1.02 (+0.1, n=896) | 2.30 (-1.9, n=1837) | 1.49 (-1.2, n=1707) |
| 49-72 h | 2.14 (-0.2, n=1407) | 1.24 (+0.4, n=724) | 2.49 (-2.0, n=1660) | 2.08 (-1.6, n=1505) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1464) | 1.02 (+0.9, n=750) | 1.29 (-1.2, n=1576) | 1.45 (-1.2, n=1469) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=202) | 1.80 (-0.9, n=183) |
| Makarska | 3.08 (-3.1, n=1464) | 1.11 (-0.3, n=750) | 4.62 (-4.6, n=1576) | 2.19 (-2.2, n=1469) |
| Hvar | 0.97 (-0.3, n=1463) | 0.89 (-0.2, n=749) | 1.00 (-0.6, n=1574) | 1.29 (-0.9, n=1468) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=730) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.17 mm (n=2649) | caught 61%, false 42%, 0.20 mm (n=1294) | caught 90%, false 64%, 0.23 mm (n=2848) | caught 52%, false 55%, 0.18 mm (n=2795) |
| 0-24 h | caught 36%, false 44%, 0.28 mm (n=1052) | caught 63%, false 33%, 0.25 mm (n=514) | caught 91%, false 62%, 0.32 mm (n=1088) | caught 59%, false 48%, 0.26 mm (n=1076) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=866) | caught 61%, false 50%, 0.24 mm (n=424) | caught 93%, false 61%, 0.24 mm (n=908) | caught 51%, false 56%, 0.20 mm (n=887) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=731) | caught 33%, false 70%, 0.09 mm (n=356) | caught 72%, false 82%, 0.10 mm (n=852) | caught 12%, false 92%, 0.06 mm (n=832) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.42 mm (n=6960) | caught 45%, false 35%, 0.39 mm (n=3390) | caught 79%, false 52%, 0.42 mm (n=7505) | caught 46%, false 41%, 0.41 mm (n=7345) |
| 0-24 h | caught 39%, false 29%, 0.64 mm (n=2800) | caught 48%, false 26%, 0.58 mm (n=1370) | caught 82%, false 43%, 0.56 mm (n=2895) | caught 51%, false 31%, 0.59 mm (n=2860) |
| 25-48 h | caught 17%, false 57%, 0.41 mm (n=2320) | caught 46%, false 40%, 0.36 mm (n=1130) | caught 83%, false 53%, 0.46 mm (n=2440) | caught 46%, false 46%, 0.44 mm (n=2380) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1840) | caught 14%, false 82%, 0.16 mm (n=890) | caught 56%, false 79%, 0.17 mm (n=2170) | caught 17%, false 79%, 0.12 mm (n=2105) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.6, n=1393) | 1.83 (-0.8, n=750) | 1.84 (-1.1, n=1576) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
