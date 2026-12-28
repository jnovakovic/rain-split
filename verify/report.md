# Forecast check

Updated 2026-12-28T18:54Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.02 (-0.1, n=8132) | 1.15 (+0.1, n=4127) | 2.49 (-2.0, n=8655) | 1.62 (-1.2, n=8262) |
| 0-24 h | 1.93 (-0.2, n=3054) | 1.07 (-0.1, n=1547) | 2.27 (-1.8, n=3118) | 1.33 (-1.0, n=3010) |
| 25-48 h | 2.05 (-0.2, n=2711) | 1.12 (+0.0, n=1376) | 2.52 (-2.0, n=2797) | 1.44 (-1.0, n=2667) |
| 49-72 h | 2.11 (+0.1, n=2367) | 1.27 (+0.2, n=1204) | 2.70 (-2.2, n=2740) | 2.13 (-1.6, n=2585) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.11 (+2.1, n=2268) | 0.94 (+0.6, n=1152) | 1.65 (-1.6, n=2412) | 1.65 (-1.4, n=2307) |
| Sinj | 2.15 (-1.2, n=282) | 1.83 (-0.6, n=144) | 3.55 (-3.5, n=303) | 1.97 (-0.8, n=282) |
| Makarska | 2.90 (-2.9, n=2268) | 1.29 (-0.2, n=1152) | 4.79 (-4.8, n=2412) | 2.08 (-2.0, n=2307) |
| Hvar | 1.07 (-0.1, n=2267) | 1.04 (-0.1, n=1151) | 1.19 (-0.7, n=2410) | 1.29 (-0.8, n=2306) |
| Komiža | 1.96 (+1.5, n=1047) | 1.34 (-0.0, n=528) | 1.85 (+0.7, n=1118) | 1.15 (-0.0, n=1060) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4257) | caught 61%, false 42%, 0.13 mm (n=2098) | caught 90%, false 64%, 0.14 mm (n=4520) | caught 52%, false 55%, 0.11 mm (n=4471) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1588) | caught 63%, false 33%, 0.16 mm (n=782) | caught 91%, false 62%, 0.22 mm (n=1622) | caught 59%, false 48%, 0.17 mm (n=1612) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1402) | caught 61%, false 50%, 0.15 mm (n=692) | caught 93%, false 61%, 0.15 mm (n=1444) | caught 51%, false 56%, 0.13 mm (n=1423) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1267) | caught 33%, false 70%, 0.05 mm (n=624) | caught 72%, false 82%, 0.06 mm (n=1454) | caught 12%, false 92%, 0.04 mm (n=1436) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.27 mm (n=10980) | caught 44%, false 35%, 0.25 mm (n=5400) | caught 78%, false 52%, 0.27 mm (n=11685) | caught 45%, false 41%, 0.26 mm (n=11535) |
| 0-24 h | caught 38%, false 29%, 0.43 mm (n=4140) | caught 48%, false 26%, 0.39 mm (n=2040) | caught 81%, false 43%, 0.39 mm (n=4230) | caught 50%, false 31%, 0.40 mm (n=4200) |
| 25-48 h | caught 17%, false 57%, 0.26 mm (n=3660) | caught 45%, false 40%, 0.22 mm (n=1800) | caught 81%, false 53%, 0.30 mm (n=3780) | caught 45%, false 46%, 0.28 mm (n=3720) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3180) | caught 12%, false 82%, 0.09 mm (n=1560) | caught 52%, false 79%, 0.10 mm (n=3675) | caught 16%, false 79%, 0.07 mm (n=3615) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-1.0, n=2130) | 1.89 (-1.1, n=1152) | 1.91 (-1.4, n=2412) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
