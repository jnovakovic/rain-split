# Forecast check

Updated 2026-12-29T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.0, n=9204) | 1.18 (+0.1, n=4667) | 2.47 (-1.9, n=9775) | 1.60 (-1.2, n=9384) |
| 0-24 h | 2.03 (-0.1, n=3410) | 1.11 (+0.0, n=1727) | 2.28 (-1.7, n=3470) | 1.31 (-0.9, n=3370) |
| 25-48 h | 2.14 (-0.1, n=3071) | 1.17 (+0.1, n=1556) | 2.49 (-1.9, n=3157) | 1.43 (-1.0, n=3027) |
| 49-72 h | 2.23 (+0.1, n=2723) | 1.30 (+0.3, n=1384) | 2.66 (-2.0, n=3148) | 2.09 (-1.6, n=2987) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.25 (+2.2, n=2566) | 0.94 (+0.6, n=1302) | 1.69 (-1.6, n=2723) | 1.61 (-1.4, n=2619) |
| Sinj | 2.33 (-0.8, n=318) | 2.17 (-0.2, n=162) | 3.42 (-3.0, n=341) | 2.18 (-0.4, n=319) |
| Makarska | 3.00 (-3.0, n=2566) | 1.31 (-0.1, n=1302) | 4.60 (-4.6, n=2723) | 2.07 (-2.0, n=2619) |
| Hvar | 1.12 (+0.0, n=2565) | 1.09 (+0.0, n=1301) | 1.24 (-0.5, n=2721) | 1.25 (-0.8, n=2618) |
| Komiža | 2.07 (+1.6, n=1189) | 1.37 (+0.0, n=600) | 1.97 (+0.8, n=1267) | 1.16 (-0.0, n=1209) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4855) | caught 61%, false 42%, 0.11 mm (n=2398) | caught 90%, false 64%, 0.13 mm (n=5142) | caught 52%, false 55%, 0.10 mm (n=5095) |
| 0-24 h | caught 36%, false 44%, 0.17 mm (n=1786) | caught 63%, false 33%, 0.15 mm (n=882) | caught 91%, false 62%, 0.19 mm (n=1818) | caught 59%, false 48%, 0.16 mm (n=1812) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1602) | caught 61%, false 50%, 0.13 mm (n=792) | caught 93%, false 61%, 0.13 mm (n=1644) | caught 51%, false 56%, 0.11 mm (n=1623) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1467) | caught 33%, false 70%, 0.04 mm (n=724) | caught 72%, false 82%, 0.05 mm (n=1680) | caught 12%, false 92%, 0.03 mm (n=1660) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.24 mm (n=12475) | caught 44%, false 35%, 0.22 mm (n=6150) | caught 78%, false 52%, 0.24 mm (n=13240) | caught 45%, false 41%, 0.23 mm (n=13095) |
| 0-24 h | caught 38%, false 29%, 0.39 mm (n=4635) | caught 48%, false 26%, 0.34 mm (n=2290) | caught 81%, false 43%, 0.35 mm (n=4720) | caught 50%, false 31%, 0.36 mm (n=4700) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4160) | caught 45%, false 40%, 0.20 mm (n=2050) | caught 81%, false 53%, 0.26 mm (n=4280) | caught 45%, false 46%, 0.25 mm (n=4220) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3680) | caught 12%, false 82%, 0.08 mm (n=1810) | caught 52%, false 79%, 0.09 mm (n=4240) | caught 16%, false 79%, 0.06 mm (n=4175) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.9, n=2404) | 1.81 (-1.0, n=1302) | 1.81 (-1.3, n=2723) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
