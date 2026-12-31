# Forecast check

Updated 2026-12-31T15:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.15 (-0.1, n=11039) | 1.18 (+0.2, n=5591) | 2.38 (-1.8, n=11725) | 1.58 (-1.1, n=11305) |
| 0-24 h | 2.06 (-0.1, n=4030) | 1.12 (+0.1, n=2035) | 2.25 (-1.7, n=4107) | 1.30 (-0.9, n=3986) |
| 25-48 h | 2.16 (-0.1, n=3687) | 1.16 (+0.2, n=1864) | 2.40 (-1.8, n=3773) | 1.42 (-1.0, n=3643) |
| 49-72 h | 2.23 (+0.1, n=3322) | 1.26 (+0.3, n=1692) | 2.51 (-1.9, n=3845) | 2.04 (-1.5, n=3676) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.29 (+2.3, n=3078) | 0.98 (+0.7, n=1560) | 1.61 (-1.5, n=3267) | 1.48 (-1.2, n=3156) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.13 (-3.1, n=3078) | 1.35 (-0.0, n=1560) | 4.47 (-4.5, n=3267) | 2.10 (-2.0, n=3156) |
| Hvar | 1.11 (-0.1, n=3065) | 1.02 (+0.0, n=1553) | 1.21 (-0.5, n=3253) | 1.28 (-0.8, n=3142) |
| Komiža | 1.90 (+1.5, n=1429) | 1.29 (-0.1, n=720) | 1.80 (+0.7, n=1521) | 1.10 (-0.0, n=1458) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 57%, 0.08 mm (n=5889) | caught 61%, false 47%, 0.09 mm (n=2914) | caught 90%, false 73%, 0.12 mm (n=6230) | caught 51%, false 59%, 0.09 mm (n=6169) |
| 0-24 h | caught 37%, false 46%, 0.14 mm (n=2132) | caught 63%, false 35%, 0.12 mm (n=1054) | caught 91%, false 67%, 0.17 mm (n=2174) | caught 57%, false 48%, 0.13 mm (n=2156) |
| 25-48 h | caught 11%, false 74%, 0.07 mm (n=1946) | caught 63%, false 54%, 0.11 mm (n=964) | caught 93%, false 69%, 0.13 mm (n=1988) | caught 49%, false 57%, 0.09 mm (n=1967) |
| 49-72 h | caught 17%, false 83%, 0.02 mm (n=1811) | caught 36%, false 79%, 0.04 mm (n=896) | caught 76%, false 89%, 0.06 mm (n=2068) | caught 14%, false 94%, 0.03 mm (n=2046) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 46%, 0.20 mm (n=15060) | caught 38%, false 40%, 0.18 mm (n=7440) | caught 73%, false 58%, 0.21 mm (n=15960) | caught 41%, false 49%, 0.20 mm (n=15780) |
| 0-24 h | caught 36%, false 32%, 0.33 mm (n=5500) | caught 44%, false 27%, 0.29 mm (n=2720) | caught 78%, false 47%, 0.30 mm (n=5610) | caught 48%, false 35%, 0.31 mm (n=5560) |
| 25-48 h | caught 15%, false 64%, 0.19 mm (n=5020) | caught 39%, false 45%, 0.17 mm (n=2480) | caught 76%, false 58%, 0.23 mm (n=5140) | caught 41%, false 52%, 0.21 mm (n=5080) |
| 49-72 h | caught 8%, false 81%, 0.05 mm (n=4540) | caught 10%, false 84%, 0.07 mm (n=2240) | caught 49%, false 82%, 0.09 mm (n=5210) | caught 18%, false 82%, 0.06 mm (n=5140) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.6, n=2878) | 1.79 (-0.9, n=1560) | 1.82 (-1.3, n=3267) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
