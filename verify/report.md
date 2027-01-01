# Forecast check

Updated 2027-01-01T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11719) | 1.17 (+0.2, n=5933) | 2.37 (-1.8, n=12416) | 1.57 (-1.1, n=12019) |
| 0-24 h | 2.02 (-0.1, n=4254) | 1.13 (+0.1, n=2149) | 2.24 (-1.7, n=4315) | 1.30 (-0.9, n=4214) |
| 25-48 h | 2.12 (-0.1, n=3915) | 1.15 (+0.2, n=1978) | 2.38 (-1.8, n=4001) | 1.41 (-1.0, n=3871) |
| 49-72 h | 2.19 (+0.0, n=3550) | 1.24 (+0.3, n=1806) | 2.49 (-1.9, n=4100) | 2.02 (-1.5, n=3934) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.22 (+2.2, n=3281) | 0.97 (+0.7, n=1662) | 1.59 (-1.5, n=3473) | 1.45 (-1.2, n=3369) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=442) | 2.25 (-0.1, n=418) |
| Makarska | 3.08 (-3.0, n=3281) | 1.36 (-0.1, n=1662) | 4.44 (-4.4, n=3473) | 2.14 (-2.1, n=3369) |
| Hvar | 1.07 (-0.1, n=3256) | 1.01 (+0.0, n=1649) | 1.20 (-0.5, n=3446) | 1.25 (-0.8, n=3343) |
| Komiža | 1.85 (+1.4, n=1488) | 1.27 (-0.1, n=750) | 1.77 (+0.7, n=1582) | 1.08 (-0.0, n=1520) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6295) | caught 66%, false 54%, 0.12 mm (n=3118) | caught 92%, false 76%, 0.19 mm (n=6642) | caught 57%, false 62%, 0.10 mm (n=6595) |
| 0-24 h | caught 41%, false 50%, 0.16 mm (n=2266) | caught 65%, false 42%, 0.14 mm (n=1122) | caught 92%, false 71%, 0.23 mm (n=2298) | caught 60%, false 51%, 0.14 mm (n=2292) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2082) | caught 67%, false 58%, 0.13 mm (n=1032) | caught 94%, false 73%, 0.20 mm (n=2124) | caught 55%, false 59%, 0.10 mm (n=2103) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1947) | caught 67%, false 73%, 0.07 mm (n=964) | caught 86%, false 87%, 0.14 mm (n=2220) | caught 48%, false 84%, 0.07 mm (n=2200) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16075) | caught 41%, false 38%, 0.21 mm (n=7950) | caught 77%, false 55%, 0.24 mm (n=16990) | caught 46%, false 43%, 0.21 mm (n=16845) |
| 0-24 h | caught 39%, false 28%, 0.34 mm (n=5835) | caught 44%, false 29%, 0.32 mm (n=2890) | caught 79%, false 46%, 0.32 mm (n=5920) | caught 49%, false 33%, 0.32 mm (n=5900) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5360) | caught 41%, false 41%, 0.18 mm (n=2650) | caught 79%, false 54%, 0.27 mm (n=5480) | caught 46%, false 45%, 0.23 mm (n=5420) |
| 49-72 h | caught 33%, false 44%, 0.09 mm (n=4880) | caught 31%, false 56%, 0.10 mm (n=2410) | caught 68%, false 69%, 0.14 mm (n=5590) | caught 42%, false 57%, 0.09 mm (n=5525) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.6, n=3064) | 1.82 (-0.9, n=1662) | 1.86 (-1.3, n=3473) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
