# Forecast check

Updated 2027-01-01T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11579) | 1.18 (+0.2, n=5861) | 2.37 (-1.8, n=12284) | 1.58 (-1.2, n=11867) |
| 0-24 h | 2.02 (-0.1, n=4210) | 1.13 (+0.1, n=2125) | 2.24 (-1.7, n=4283) | 1.30 (-0.9, n=4166) |
| 25-48 h | 2.12 (-0.1, n=3867) | 1.16 (+0.2, n=1954) | 2.39 (-1.8, n=3953) | 1.42 (-1.0, n=3823) |
| 49-72 h | 2.19 (+0.0, n=3502) | 1.25 (+0.3, n=1782) | 2.50 (-1.9, n=4048) | 2.03 (-1.5, n=3878) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.23 (+2.2, n=3246) | 0.98 (+0.7, n=1644) | 1.59 (-1.5, n=3440) | 1.46 (-1.2, n=3331) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=431) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3246) | 1.36 (-0.1, n=1644) | 4.47 (-4.5, n=3440) | 2.14 (-2.1, n=3331) |
| Hvar | 1.08 (-0.1, n=3221) | 1.01 (+0.0, n=1631) | 1.20 (-0.5, n=3413) | 1.26 (-0.8, n=3305) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1560) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6225) | caught 66%, false 54%, 0.12 mm (n=3082) | caught 91%, false 76%, 0.19 mm (n=6576) | caught 57%, false 62%, 0.10 mm (n=6519) |
| 0-24 h | caught 41%, false 50%, 0.16 mm (n=2244) | caught 65%, false 42%, 0.14 mm (n=1110) | caught 92%, false 71%, 0.23 mm (n=2282) | caught 61%, false 50%, 0.14 mm (n=2268) |
| 25-48 h | caught 23%, false 69%, 0.09 mm (n=2058) | caught 70%, false 58%, 0.13 mm (n=1020) | caught 94%, false 73%, 0.19 mm (n=2100) | caught 55%, false 59%, 0.10 mm (n=2079) |
| 49-72 h | caught 49%, false 70%, 0.04 mm (n=1923) | caught 63%, false 74%, 0.06 mm (n=952) | caught 85%, false 88%, 0.14 mm (n=2194) | caught 44%, false 85%, 0.06 mm (n=2172) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 35%, false 36%, 0.22 mm (n=15900) | caught 43%, false 39%, 0.21 mm (n=7860) | caught 78%, false 55%, 0.24 mm (n=16825) | caught 47%, false 43%, 0.21 mm (n=16655) |
| 0-24 h | caught 40%, false 28%, 0.34 mm (n=5780) | caught 46%, false 29%, 0.32 mm (n=2860) | caught 80%, false 47%, 0.32 mm (n=5880) | caught 50%, false 33%, 0.32 mm (n=5840) |
| 25-48 h | caught 27%, false 46%, 0.21 mm (n=5300) | caught 44%, false 41%, 0.18 mm (n=2620) | caught 80%, false 55%, 0.26 mm (n=5420) | caught 47%, false 45%, 0.23 mm (n=5360) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=4820) | caught 34%, false 58%, 0.10 mm (n=2380) | caught 69%, false 70%, 0.13 mm (n=5525) | caught 42%, false 59%, 0.09 mm (n=5455) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=3032) | 1.83 (-0.9, n=1644) | 1.87 (-1.3, n=3440) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
