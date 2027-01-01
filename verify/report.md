# Forecast check

Updated 2027-01-01T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=12383) | 1.17 (+0.1, n=6263) | 2.34 (-1.8, n=13120) | 1.57 (-1.1, n=12704) |
| 0-24 h | 2.02 (-0.2, n=4478) | 1.13 (+0.1, n=2259) | 2.22 (-1.6, n=4549) | 1.30 (-0.9, n=4434) |
| 25-48 h | 2.12 (-0.2, n=4135) | 1.15 (+0.1, n=2088) | 2.36 (-1.8, n=4221) | 1.41 (-1.0, n=4091) |
| 49-72 h | 2.20 (-0.0, n=3770) | 1.24 (+0.2, n=1916) | 2.46 (-1.8, n=4350) | 2.02 (-1.5, n=4179) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=3462) | 0.96 (+0.7, n=1752) | 1.56 (-1.5, n=3665) | 1.44 (-1.2, n=3556) |
| Sinj | 2.32 (-0.6, n=437) | 2.13 (+0.2, n=222) | 3.30 (-2.4, n=468) | 2.22 (-0.1, n=442) |
| Makarska | 3.15 (-3.1, n=3462) | 1.35 (-0.1, n=1752) | 4.40 (-4.4, n=3665) | 2.16 (-2.1, n=3556) |
| Hvar | 1.09 (-0.1, n=3437) | 1.02 (+0.0, n=1739) | 1.21 (-0.4, n=3638) | 1.25 (-0.8, n=3530) |
| Komiža | 1.82 (+1.4, n=1585) | 1.28 (-0.1, n=798) | 1.76 (+0.7, n=1684) | 1.07 (-0.1, n=1620) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6657) | caught 66%, false 54%, 0.11 mm (n=3298) | caught 92%, false 76%, 0.18 mm (n=7026) | caught 57%, false 62%, 0.10 mm (n=6969) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2388) | caught 65%, false 42%, 0.14 mm (n=1182) | caught 92%, false 71%, 0.23 mm (n=2426) | caught 60%, false 51%, 0.13 mm (n=2412) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2202) | caught 67%, false 59%, 0.12 mm (n=1092) | caught 94%, false 73%, 0.19 mm (n=2244) | caught 55%, false 59%, 0.10 mm (n=2223) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2067) | caught 67%, false 73%, 0.06 mm (n=1024) | caught 86%, false 87%, 0.13 mm (n=2356) | caught 48%, false 84%, 0.06 mm (n=2334) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.21 mm (n=16980) | caught 41%, false 39%, 0.20 mm (n=8400) | caught 76%, false 56%, 0.23 mm (n=17950) | caught 46%, false 43%, 0.20 mm (n=17780) |
| 0-24 h | caught 38%, false 29%, 0.32 mm (n=6140) | caught 44%, false 29%, 0.30 mm (n=3040) | caught 79%, false 47%, 0.31 mm (n=6240) | caught 49%, false 33%, 0.30 mm (n=6200) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5660) | caught 41%, false 42%, 0.18 mm (n=2800) | caught 79%, false 56%, 0.25 mm (n=5780) | caught 46%, false 45%, 0.21 mm (n=5720) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5180) | caught 31%, false 57%, 0.10 mm (n=2560) | caught 68%, false 70%, 0.13 mm (n=5930) | caught 42%, false 59%, 0.09 mm (n=5860) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3230) | 1.78 (-0.9, n=1752) | 1.83 (-1.3, n=3665) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
