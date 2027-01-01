# Forecast check

Updated 2027-01-01T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=12059) | 1.17 (+0.1, n=6101) | 2.35 (-1.8, n=12788) | 1.57 (-1.1, n=12367) |
| 0-24 h | 2.00 (-0.2, n=4370) | 1.13 (+0.1, n=2205) | 2.22 (-1.7, n=4447) | 1.30 (-0.9, n=4326) |
| 25-48 h | 2.10 (-0.2, n=4027) | 1.15 (+0.1, n=2034) | 2.37 (-1.8, n=4113) | 1.41 (-1.0, n=3983) |
| 49-72 h | 2.18 (-0.0, n=3662) | 1.24 (+0.2, n=1862) | 2.46 (-1.9, n=4228) | 2.02 (-1.5, n=4058) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=3366) | 0.96 (+0.7, n=1704) | 1.58 (-1.5, n=3567) | 1.45 (-1.2, n=3456) |
| Sinj | 2.38 (-0.6, n=425) | 2.13 (+0.1, n=216) | 3.37 (-2.5, n=455) | 2.25 (-0.1, n=430) |
| Makarska | 3.11 (-3.1, n=3366) | 1.37 (-0.1, n=1704) | 4.42 (-4.4, n=3567) | 2.15 (-2.1, n=3456) |
| Hvar | 1.07 (-0.1, n=3341) | 1.01 (+0.0, n=1691) | 1.19 (-0.5, n=3540) | 1.24 (-0.8, n=3430) |
| Komiža | 1.81 (+1.4, n=1561) | 1.29 (-0.2, n=786) | 1.74 (+0.7, n=1659) | 1.07 (-0.1, n=1595) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6465) | caught 66%, false 54%, 0.11 mm (n=3202) | caught 92%, false 76%, 0.19 mm (n=6830) | caught 57%, false 62%, 0.10 mm (n=6769) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2324) | caught 65%, false 42%, 0.14 mm (n=1150) | caught 92%, false 70%, 0.23 mm (n=2366) | caught 60%, false 51%, 0.14 mm (n=2348) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2138) | caught 67%, false 58%, 0.13 mm (n=1060) | caught 94%, false 73%, 0.19 mm (n=2180) | caught 55%, false 59%, 0.10 mm (n=2159) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2003) | caught 67%, false 73%, 0.06 mm (n=992) | caught 86%, false 87%, 0.13 mm (n=2284) | caught 48%, false 84%, 0.07 mm (n=2262) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=16500) | caught 41%, false 39%, 0.20 mm (n=8160) | caught 76%, false 55%, 0.24 mm (n=17460) | caught 46%, false 43%, 0.21 mm (n=17280) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=5980) | caught 44%, false 29%, 0.31 mm (n=2960) | caught 79%, false 46%, 0.32 mm (n=6090) | caught 49%, false 33%, 0.31 mm (n=6040) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5500) | caught 41%, false 42%, 0.18 mm (n=2720) | caught 79%, false 55%, 0.26 mm (n=5620) | caught 46%, false 45%, 0.22 mm (n=5560) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=5020) | caught 31%, false 57%, 0.10 mm (n=2480) | caught 68%, false 69%, 0.13 mm (n=5750) | caught 42%, false 59%, 0.09 mm (n=5680) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3142) | 1.80 (-0.9, n=1704) | 1.85 (-1.3, n=3567) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
