# Forecast check

Updated 2027-01-02T08:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.2, n=12739) | 1.17 (+0.1, n=6419) | 2.34 (-1.8, n=13479) | 1.57 (-1.2, n=13081) |
| 0-24 h | 2.01 (-0.2, n=4594) | 1.12 (+0.1, n=2295) | 2.21 (-1.6, n=4655) | 1.28 (-0.9, n=4554) |
| 25-48 h | 2.12 (-0.2, n=4255) | 1.15 (+0.1, n=2148) | 2.35 (-1.8, n=4341) | 1.41 (-1.0, n=4211) |
| 49-72 h | 2.20 (-0.1, n=3890) | 1.24 (+0.2, n=1976) | 2.46 (-1.9, n=4483) | 2.03 (-1.6, n=4316) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.16 (+2.1, n=3569) | 0.94 (+0.6, n=1799) | 1.55 (-1.5, n=3773) | 1.42 (-1.2, n=3669) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=480) | 2.23 (-0.2, n=455) |
| Makarska | 3.19 (-3.2, n=3569) | 1.36 (-0.2, n=1799) | 4.41 (-4.4, n=3773) | 2.19 (-2.1, n=3669) |
| Hvar | 1.07 (-0.1, n=3544) | 1.03 (-0.0, n=1786) | 1.19 (-0.4, n=3746) | 1.25 (-0.8, n=3643) |
| Komiža | 1.80 (+1.4, n=1608) | 1.28 (-0.2, n=808) | 1.74 (+0.7, n=1707) | 1.07 (-0.1, n=1645) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6871) | caught 66%, false 56%, 0.11 mm (n=3392) | caught 92%, false 78%, 0.18 mm (n=7242) | caught 57%, false 63%, 0.10 mm (n=7195) |
| 0-24 h | caught 41%, false 51%, 0.14 mm (n=2458) | caught 65%, false 45%, 0.14 mm (n=1204) | caught 92%, false 73%, 0.23 mm (n=2490) | caught 60%, false 51%, 0.13 mm (n=2484) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2274) | caught 67%, false 62%, 0.12 mm (n=1128) | caught 94%, false 76%, 0.19 mm (n=2316) | caught 55%, false 59%, 0.09 mm (n=2295) |
| 49-72 h | caught 53%, false 68%, 0.04 mm (n=2139) | caught 67%, false 73%, 0.06 mm (n=1060) | caught 86%, false 88%, 0.13 mm (n=2436) | caught 48%, false 85%, 0.06 mm (n=2416) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.20 mm (n=17515) | caught 41%, false 41%, 0.19 mm (n=8635) | caught 76%, false 58%, 0.23 mm (n=18490) | caught 46%, false 44%, 0.20 mm (n=18345) |
| 0-24 h | caught 38%, false 30%, 0.31 mm (n=6315) | caught 44%, false 31%, 0.30 mm (n=3095) | caught 79%, false 50%, 0.31 mm (n=6400) | caught 49%, false 34%, 0.29 mm (n=6380) |
| 25-48 h | caught 26%, false 45%, 0.19 mm (n=5840) | caught 41%, false 46%, 0.17 mm (n=2890) | caught 79%, false 59%, 0.25 mm (n=5960) | caught 46%, false 45%, 0.21 mm (n=5900) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5360) | caught 31%, false 57%, 0.09 mm (n=2650) | caught 68%, false 71%, 0.13 mm (n=6130) | caught 42%, false 61%, 0.09 mm (n=6065) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3328) | 1.81 (-0.9, n=1799) | 1.84 (-1.3, n=3773) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
