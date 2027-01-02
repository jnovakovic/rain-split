# Forecast check

Updated 2027-01-02T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.2, n=12887) | 1.17 (+0.1, n=6479) | 2.33 (-1.8, n=13643) | 1.57 (-1.2, n=13229) |
| 0-24 h | 2.00 (-0.2, n=4646) | 1.12 (+0.1, n=2307) | 2.20 (-1.6, n=4715) | 1.28 (-0.9, n=4602) |
| 25-48 h | 2.10 (-0.2, n=4303) | 1.14 (+0.1, n=2172) | 2.34 (-1.8, n=4389) | 1.40 (-1.0, n=4259) |
| 49-72 h | 2.19 (-0.1, n=3938) | 1.24 (+0.2, n=2000) | 2.45 (-1.9, n=4539) | 2.03 (-1.6, n=4368) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.15 (+2.1, n=3606) | 0.94 (+0.6, n=1814) | 1.55 (-1.5, n=3815) | 1.42 (-1.2, n=3706) |
| Sinj | 2.34 (-0.6, n=449) | 2.14 (+0.1, n=227) | 3.31 (-2.5, n=481) | 2.23 (-0.2, n=455) |
| Makarska | 3.18 (-3.1, n=3606) | 1.36 (-0.2, n=1814) | 4.41 (-4.4, n=3815) | 2.19 (-2.1, n=3706) |
| Hvar | 1.07 (-0.1, n=3581) | 1.02 (-0.0, n=1801) | 1.19 (-0.4, n=3788) | 1.24 (-0.8, n=3680) |
| Komiža | 1.77 (+1.3, n=1645) | 1.28 (-0.2, n=823) | 1.71 (+0.7, n=1744) | 1.05 (-0.1, n=1682) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 60%, 0.09 mm (n=6945) | caught 66%, false 58%, 0.11 mm (n=3422) | caught 92%, false 79%, 0.19 mm (n=7326) | caught 57%, false 64%, 0.10 mm (n=7269) |
| 0-24 h | caught 41%, false 52%, 0.14 mm (n=2484) | caught 65%, false 46%, 0.14 mm (n=1210) | caught 92%, false 74%, 0.23 mm (n=2522) | caught 60%, false 52%, 0.13 mm (n=2508) |
| 25-48 h | caught 25%, false 68%, 0.08 mm (n=2298) | caught 67%, false 64%, 0.12 mm (n=1140) | caught 94%, false 77%, 0.19 mm (n=2340) | caught 55%, false 59%, 0.09 mm (n=2319) |
| 49-72 h | caught 53%, false 68%, 0.04 mm (n=2163) | caught 67%, false 74%, 0.06 mm (n=1072) | caught 86%, false 89%, 0.13 mm (n=2464) | caught 48%, false 86%, 0.06 mm (n=2442) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 37%, 0.20 mm (n=17700) | caught 41%, false 41%, 0.19 mm (n=8710) | caught 76%, false 58%, 0.23 mm (n=18700) | caught 45%, false 44%, 0.20 mm (n=18530) |
| 0-24 h | caught 38%, false 30%, 0.31 mm (n=6380) | caught 44%, false 31%, 0.30 mm (n=3110) | caught 79%, false 51%, 0.31 mm (n=6480) | caught 48%, false 34%, 0.29 mm (n=6440) |
| 25-48 h | caught 25%, false 45%, 0.19 mm (n=5900) | caught 40%, false 46%, 0.17 mm (n=2920) | caught 78%, false 59%, 0.25 mm (n=6020) | caught 44%, false 45%, 0.21 mm (n=5960) |
| 49-72 h | caught 31%, false 45%, 0.08 mm (n=5420) | caught 32%, false 56%, 0.09 mm (n=2680) | caught 67%, false 70%, 0.13 mm (n=6200) | caught 41%, false 61%, 0.09 mm (n=6130) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3362) | 1.82 (-0.9, n=1814) | 1.86 (-1.3, n=3815) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
