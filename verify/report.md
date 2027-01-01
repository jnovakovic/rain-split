# Forecast check

Updated 2027-01-01T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=11963) | 1.17 (+0.1, n=6053) | 2.35 (-1.8, n=12668) | 1.57 (-1.1, n=12271) |
| 0-24 h | 2.01 (-0.2, n=4338) | 1.13 (+0.1, n=2189) | 2.23 (-1.7, n=4399) | 1.30 (-0.9, n=4294) |
| 25-48 h | 2.10 (-0.2, n=3995) | 1.15 (+0.1, n=2018) | 2.37 (-1.8, n=4081) | 1.41 (-1.0, n=3951) |
| 49-72 h | 2.18 (-0.0, n=3630) | 1.24 (+0.2, n=1846) | 2.47 (-1.9, n=4188) | 2.02 (-1.5, n=4026) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=3342) | 0.96 (+0.7, n=1692) | 1.58 (-1.5, n=3537) | 1.45 (-1.2, n=3432) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=443) | 2.25 (-0.1, n=418) |
| Makarska | 3.11 (-3.1, n=3342) | 1.37 (-0.1, n=1692) | 4.42 (-4.4, n=3537) | 2.15 (-2.1, n=3432) |
| Hvar | 1.07 (-0.1, n=3317) | 1.01 (+0.0, n=1679) | 1.20 (-0.5, n=3510) | 1.24 (-0.8, n=3406) |
| Komiža | 1.81 (+1.4, n=1549) | 1.28 (-0.1, n=780) | 1.75 (+0.7, n=1641) | 1.07 (-0.1, n=1583) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6417) | caught 66%, false 54%, 0.11 mm (n=3178) | caught 92%, false 76%, 0.19 mm (n=6770) | caught 57%, false 62%, 0.10 mm (n=6721) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2308) | caught 65%, false 42%, 0.14 mm (n=1142) | caught 92%, false 70%, 0.23 mm (n=2342) | caught 60%, false 51%, 0.14 mm (n=2332) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2122) | caught 67%, false 58%, 0.13 mm (n=1052) | caught 94%, false 73%, 0.19 mm (n=2164) | caught 55%, false 59%, 0.10 mm (n=2143) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1987) | caught 67%, false 73%, 0.06 mm (n=984) | caught 86%, false 87%, 0.14 mm (n=2264) | caught 48%, false 84%, 0.07 mm (n=2246) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16380) | caught 41%, false 39%, 0.20 mm (n=8100) | caught 77%, false 55%, 0.24 mm (n=17310) | caught 46%, false 43%, 0.21 mm (n=17160) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=5940) | caught 44%, false 29%, 0.31 mm (n=2940) | caught 79%, false 46%, 0.32 mm (n=6030) | caught 49%, false 33%, 0.31 mm (n=6000) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5460) | caught 41%, false 42%, 0.18 mm (n=2700) | caught 79%, false 55%, 0.26 mm (n=5580) | caught 46%, false 45%, 0.22 mm (n=5520) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=4980) | caught 31%, false 57%, 0.10 mm (n=2460) | caught 68%, false 69%, 0.13 mm (n=5700) | caught 42%, false 58%, 0.09 mm (n=5640) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3120) | 1.81 (-0.9, n=1692) | 1.85 (-1.3, n=3537) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
