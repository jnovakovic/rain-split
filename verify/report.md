# Forecast check

Updated 2027-01-02T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=12419) | 1.17 (+0.1, n=6281) | 2.34 (-1.8, n=13153) | 1.57 (-1.1, n=12743) |
| 0-24 h | 2.02 (-0.2, n=4490) | 1.12 (+0.1, n=2265) | 2.22 (-1.6, n=4558) | 1.30 (-0.9, n=4446) |
| 25-48 h | 2.12 (-0.2, n=4147) | 1.15 (+0.1, n=2094) | 2.36 (-1.8, n=4233) | 1.41 (-1.0, n=4103) |
| 49-72 h | 2.20 (-0.0, n=3782) | 1.24 (+0.2, n=1922) | 2.46 (-1.8, n=4362) | 2.02 (-1.5, n=4194) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=3474) | 0.96 (+0.7, n=1758) | 1.56 (-1.5, n=3676) | 1.44 (-1.2, n=3569) |
| Sinj | 2.32 (-0.6, n=437) | 2.13 (+0.2, n=222) | 3.30 (-2.4, n=468) | 2.22 (-0.1, n=442) |
| Makarska | 3.16 (-3.1, n=3474) | 1.35 (-0.1, n=1758) | 4.40 (-4.4, n=3676) | 2.17 (-2.1, n=3569) |
| Hvar | 1.09 (-0.1, n=3449) | 1.02 (+0.0, n=1745) | 1.21 (-0.4, n=3649) | 1.26 (-0.8, n=3543) |
| Komiža | 1.82 (+1.4, n=1585) | 1.28 (-0.1, n=798) | 1.76 (+0.7, n=1684) | 1.07 (-0.1, n=1620) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6681) | caught 66%, false 54%, 0.11 mm (n=3310) | caught 92%, false 76%, 0.18 mm (n=7048) | caught 57%, false 63%, 0.10 mm (n=6995) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2396) | caught 65%, false 42%, 0.14 mm (n=1186) | caught 92%, false 71%, 0.23 mm (n=2432) | caught 60%, false 51%, 0.13 mm (n=2420) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2210) | caught 67%, false 59%, 0.12 mm (n=1096) | caught 94%, false 74%, 0.19 mm (n=2252) | caught 55%, false 59%, 0.10 mm (n=2231) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2075) | caught 67%, false 73%, 0.06 mm (n=1028) | caught 86%, false 87%, 0.13 mm (n=2364) | caught 48%, false 84%, 0.06 mm (n=2344) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.21 mm (n=17040) | caught 41%, false 39%, 0.20 mm (n=8430) | caught 76%, false 56%, 0.23 mm (n=18005) | caught 46%, false 44%, 0.20 mm (n=17845) |
| 0-24 h | caught 38%, false 29%, 0.32 mm (n=6160) | caught 44%, false 29%, 0.30 mm (n=3050) | caught 79%, false 47%, 0.31 mm (n=6255) | caught 49%, false 33%, 0.30 mm (n=6220) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5680) | caught 41%, false 42%, 0.17 mm (n=2810) | caught 79%, false 56%, 0.25 mm (n=5800) | caught 46%, false 45%, 0.21 mm (n=5740) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5200) | caught 31%, false 57%, 0.09 mm (n=2570) | caught 68%, false 70%, 0.13 mm (n=5950) | caught 42%, false 60%, 0.09 mm (n=5885) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3241) | 1.78 (-0.9, n=1758) | 1.82 (-1.3, n=3676) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
