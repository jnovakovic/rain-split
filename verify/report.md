# Forecast check

Updated 2026-12-29T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=8668) | 1.16 (+0.1, n=4397) | 2.51 (-1.9, n=9213) | 1.63 (-1.2, n=8822) |
| 0-24 h | 2.02 (-0.1, n=3230) | 1.08 (+0.0, n=1637) | 2.30 (-1.7, n=3291) | 1.33 (-1.0, n=3190) |
| 25-48 h | 2.14 (-0.1, n=2891) | 1.14 (+0.1, n=1466) | 2.54 (-2.0, n=2977) | 1.46 (-1.0, n=2847) |
| 49-72 h | 2.24 (+0.1, n=2547) | 1.29 (+0.3, n=1294) | 2.72 (-2.1, n=2945) | 2.15 (-1.6, n=2785) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=2423) | 0.91 (+0.6, n=1230) | 1.75 (-1.7, n=2573) | 1.66 (-1.4, n=2469) |
| Sinj | 2.31 (-0.7, n=306) | 2.13 (-0.1, n=156) | 3.45 (-3.1, n=328) | 2.18 (-0.3, n=307) |
| Makarska | 3.06 (-3.0, n=2423) | 1.30 (-0.1, n=1230) | 4.72 (-4.7, n=2573) | 2.09 (-2.0, n=2469) |
| Hvar | 1.08 (-0.0, n=2422) | 1.07 (-0.0, n=1229) | 1.21 (-0.5, n=2571) | 1.28 (-0.8, n=2468) |
| Komiža | 2.06 (+1.6, n=1094) | 1.34 (+0.0, n=552) | 1.92 (+0.9, n=1168) | 1.18 (-0.0, n=1109) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4567) | caught 61%, false 42%, 0.12 mm (n=2254) | caught 90%, false 64%, 0.14 mm (n=4842) | caught 52%, false 55%, 0.11 mm (n=4795) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1690) | caught 63%, false 33%, 0.15 mm (n=834) | caught 91%, false 62%, 0.20 mm (n=1722) | caught 59%, false 48%, 0.16 mm (n=1716) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1506) | caught 61%, false 50%, 0.14 mm (n=744) | caught 93%, false 61%, 0.14 mm (n=1548) | caught 51%, false 56%, 0.12 mm (n=1527) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1371) | caught 33%, false 70%, 0.05 mm (n=676) | caught 72%, false 82%, 0.05 mm (n=1572) | caught 12%, false 92%, 0.03 mm (n=1552) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11755) | caught 44%, false 35%, 0.23 mm (n=5790) | caught 78%, false 52%, 0.25 mm (n=12490) | caught 45%, false 41%, 0.24 mm (n=12345) |
| 0-24 h | caught 38%, false 29%, 0.41 mm (n=4395) | caught 48%, false 26%, 0.36 mm (n=2170) | caught 81%, false 43%, 0.37 mm (n=4480) | caught 50%, false 31%, 0.38 mm (n=4460) |
| 25-48 h | caught 17%, false 57%, 0.24 mm (n=3920) | caught 45%, false 40%, 0.21 mm (n=1930) | caught 81%, false 53%, 0.28 mm (n=4040) | caught 45%, false 46%, 0.26 mm (n=3980) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3440) | caught 12%, false 82%, 0.09 mm (n=1690) | caught 52%, false 79%, 0.09 mm (n=3970) | caught 16%, false 79%, 0.07 mm (n=3905) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-1.0, n=2272) | 1.87 (-1.1, n=1230) | 1.86 (-1.3, n=2573) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
