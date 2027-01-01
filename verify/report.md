# Forecast check

Updated 2027-01-01T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11867) | 1.17 (+0.2, n=6005) | 2.36 (-1.8, n=12580) | 1.57 (-1.1, n=12167) |
| 0-24 h | 2.01 (-0.2, n=4306) | 1.12 (+0.1, n=2173) | 2.23 (-1.7, n=4375) | 1.30 (-0.9, n=4262) |
| 25-48 h | 2.11 (-0.2, n=3963) | 1.15 (+0.1, n=2002) | 2.37 (-1.8, n=4049) | 1.41 (-1.0, n=3919) |
| 49-72 h | 2.19 (-0.0, n=3598) | 1.24 (+0.3, n=1830) | 2.47 (-1.9, n=4156) | 2.02 (-1.5, n=3986) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.20 (+2.2, n=3318) | 0.97 (+0.7, n=1680) | 1.59 (-1.5, n=3515) | 1.45 (-1.2, n=3406) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=443) | 2.25 (-0.1, n=418) |
| Makarska | 3.10 (-3.1, n=3318) | 1.37 (-0.1, n=1680) | 4.43 (-4.4, n=3515) | 2.15 (-2.1, n=3406) |
| Hvar | 1.07 (-0.1, n=3293) | 1.00 (+0.0, n=1667) | 1.20 (-0.5, n=3488) | 1.25 (-0.8, n=3380) |
| Komiža | 1.83 (+1.4, n=1525) | 1.27 (-0.1, n=768) | 1.75 (+0.7, n=1619) | 1.07 (-0.0, n=1557) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6369) | caught 66%, false 54%, 0.11 mm (n=3154) | caught 92%, false 76%, 0.19 mm (n=6726) | caught 57%, false 62%, 0.10 mm (n=6669) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2292) | caught 65%, false 42%, 0.14 mm (n=1134) | caught 92%, false 70%, 0.23 mm (n=2330) | caught 60%, false 51%, 0.14 mm (n=2316) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2106) | caught 67%, false 58%, 0.13 mm (n=1044) | caught 94%, false 73%, 0.19 mm (n=2148) | caught 55%, false 59%, 0.10 mm (n=2127) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1971) | caught 67%, false 73%, 0.06 mm (n=976) | caught 86%, false 87%, 0.14 mm (n=2248) | caught 48%, false 84%, 0.07 mm (n=2226) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16260) | caught 41%, false 39%, 0.20 mm (n=8040) | caught 77%, false 55%, 0.24 mm (n=17200) | caught 46%, false 43%, 0.21 mm (n=17030) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=5900) | caught 44%, false 29%, 0.31 mm (n=2920) | caught 79%, false 46%, 0.33 mm (n=6000) | caught 49%, false 33%, 0.31 mm (n=5960) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5420) | caught 41%, false 42%, 0.18 mm (n=2680) | caught 79%, false 54%, 0.26 mm (n=5540) | caught 46%, false 45%, 0.22 mm (n=5480) |
| 49-72 h | caught 33%, false 45%, 0.09 mm (n=4940) | caught 31%, false 57%, 0.10 mm (n=2440) | caught 68%, false 69%, 0.13 mm (n=5660) | caught 42%, false 58%, 0.09 mm (n=5590) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.6, n=3098) | 1.81 (-0.9, n=1680) | 1.85 (-1.3, n=3515) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
