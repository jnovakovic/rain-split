# Forecast check

Updated 2026-12-29T17:54Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.0, n=9116) | 1.18 (+0.1, n=4619) | 2.47 (-1.9, n=9687) | 1.60 (-1.2, n=9284) |
| 0-24 h | 2.02 (-0.1, n=3382) | 1.10 (+0.0, n=1711) | 2.28 (-1.7, n=3450) | 1.32 (-0.9, n=3338) |
| 25-48 h | 2.13 (-0.1, n=3039) | 1.16 (+0.1, n=1540) | 2.49 (-1.9, n=3125) | 1.44 (-1.0, n=2995) |
| 49-72 h | 2.22 (+0.1, n=2695) | 1.29 (+0.3, n=1368) | 2.66 (-2.1, n=3112) | 2.09 (-1.6, n=2951) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=2544) | 0.94 (+0.6, n=1290) | 1.69 (-1.6, n=2701) | 1.61 (-1.4, n=2594) |
| Sinj | 2.33 (-0.8, n=318) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=341) | 2.18 (-0.4, n=319) |
| Makarska | 3.00 (-3.0, n=2544) | 1.30 (-0.1, n=1290) | 4.61 (-4.6, n=2701) | 2.07 (-2.0, n=2594) |
| Hvar | 1.10 (-0.0, n=2543) | 1.07 (+0.0, n=1289) | 1.22 (-0.5, n=2699) | 1.26 (-0.8, n=2593) |
| Komiža | 2.05 (+1.5, n=1167) | 1.38 (-0.0, n=588) | 1.95 (+0.8, n=1245) | 1.16 (-0.0, n=1184) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4809) | caught 61%, false 42%, 0.11 mm (n=2374) | caught 90%, false 64%, 0.13 mm (n=5098) | caught 52%, false 55%, 0.10 mm (n=5045) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1772) | caught 63%, false 33%, 0.15 mm (n=874) | caught 91%, false 62%, 0.19 mm (n=1808) | caught 59%, false 48%, 0.16 mm (n=1796) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1586) | caught 61%, false 50%, 0.13 mm (n=784) | caught 93%, false 61%, 0.13 mm (n=1628) | caught 51%, false 56%, 0.11 mm (n=1607) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1451) | caught 33%, false 70%, 0.05 mm (n=716) | caught 72%, false 82%, 0.05 mm (n=1662) | caught 12%, false 92%, 0.03 mm (n=1642) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12360) | caught 44%, false 35%, 0.22 mm (n=6090) | caught 78%, false 52%, 0.24 mm (n=13130) | caught 45%, false 41%, 0.23 mm (n=12970) |
| 0-24 h | caught 38%, false 29%, 0.39 mm (n=4600) | caught 48%, false 26%, 0.35 mm (n=2270) | caught 81%, false 43%, 0.35 mm (n=4695) | caught 50%, false 31%, 0.36 mm (n=4660) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4120) | caught 45%, false 40%, 0.20 mm (n=2030) | caught 81%, false 53%, 0.27 mm (n=4240) | caught 45%, false 46%, 0.25 mm (n=4180) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3640) | caught 12%, false 82%, 0.08 mm (n=1790) | caught 52%, false 79%, 0.09 mm (n=4195) | caught 16%, false 79%, 0.06 mm (n=4130) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.9, n=2383) | 1.82 (-1.1, n=1290) | 1.81 (-1.3, n=2701) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
