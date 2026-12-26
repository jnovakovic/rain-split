# Forecast check

Updated 2026-12-26T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.3, n=5360) | 1.07 (+0.1, n=2741) | 2.28 (-1.8, n=5784) | 1.62 (-1.3, n=5373) |
| 0-24 h | 1.79 (-0.3, n=2130) | 0.98 (-0.1, n=1085) | 2.07 (-1.7, n=2209) | 1.33 (-1.1, n=2086) |
| 25-48 h | 2.03 (-0.5, n=1787) | 1.03 (+0.0, n=914) | 2.32 (-1.9, n=1873) | 1.53 (-1.2, n=1743) |
| 49-72 h | 2.15 (-0.2, n=1443) | 1.25 (+0.3, n=742) | 2.53 (-2.0, n=1702) | 2.13 (-1.6, n=1544) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1500) | 1.02 (+0.9, n=768) | 1.32 (-1.3, n=1617) | 1.51 (-1.2, n=1506) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.12 (-3.1, n=203) | 1.80 (-0.9, n=183) |
| Makarska | 3.12 (-3.1, n=1500) | 1.12 (-0.4, n=768) | 4.66 (-4.7, n=1617) | 2.22 (-2.2, n=1506) |
| Hvar | 0.99 (-0.3, n=1499) | 0.90 (-0.2, n=767) | 1.01 (-0.7, n=1615) | 1.34 (-0.9, n=1505) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=732) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.17 mm (n=2721) | caught 61%, false 42%, 0.20 mm (n=1330) | caught 90%, false 64%, 0.22 mm (n=2930) | caught 52%, false 55%, 0.18 mm (n=2869) |
| 0-24 h | caught 36%, false 44%, 0.28 mm (n=1076) | caught 63%, false 33%, 0.24 mm (n=526) | caught 91%, false 62%, 0.31 mm (n=1118) | caught 59%, false 48%, 0.26 mm (n=1100) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=890) | caught 61%, false 50%, 0.24 mm (n=436) | caught 93%, false 61%, 0.23 mm (n=932) | caught 51%, false 56%, 0.20 mm (n=911) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=755) | caught 33%, false 70%, 0.09 mm (n=368) | caught 72%, false 82%, 0.10 mm (n=880) | caught 12%, false 92%, 0.06 mm (n=858) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.41 mm (n=7140) | caught 45%, false 35%, 0.38 mm (n=3480) | caught 79%, false 52%, 0.41 mm (n=7710) | caught 46%, false 41%, 0.40 mm (n=7530) |
| 0-24 h | caught 39%, false 29%, 0.63 mm (n=2860) | caught 48%, false 26%, 0.56 mm (n=1400) | caught 82%, false 43%, 0.55 mm (n=2970) | caught 51%, false 31%, 0.58 mm (n=2920) |
| 25-48 h | caught 17%, false 57%, 0.40 mm (n=2380) | caught 46%, false 40%, 0.35 mm (n=1160) | caught 83%, false 53%, 0.45 mm (n=2500) | caught 46%, false 46%, 0.43 mm (n=2440) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1900) | caught 14%, false 82%, 0.16 mm (n=920) | caught 56%, false 79%, 0.16 mm (n=2240) | caught 17%, false 79%, 0.12 mm (n=2170) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.05 (-0.7, n=1426) | 1.88 (-0.8, n=768) | 1.86 (-1.2, n=1617) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
