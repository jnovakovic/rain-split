# Forecast check

Updated 2026-12-22T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.72 (-0.4, n=2084) | 1.05 (+0.2, n=1103) | 1.73 (-1.4, n=2364) | 1.36 (-0.9, n=1962) |
| 0-24 h | 1.46 (-0.3, n=1038) | 0.95 (+0.0, n=539) | 1.59 (-1.3, n=1111) | 1.19 (-0.9, n=994) |
| 25-48 h | 1.84 (-0.6, n=695) | 0.97 (+0.2, n=368) | 1.74 (-1.3, n=781) | 1.40 (-1.0, n=651) |
| 49-72 h | 2.24 (-0.2, n=351) | 1.49 (+0.9, n=196) | 2.05 (-1.5, n=472) | 1.84 (-0.8, n=317) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.58 (+1.5, n=576) | 1.28 (+1.3, n=306) | 0.86 (-0.8, n=654) | 1.01 (-0.4, n=543) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=88) | 1.22 (-1.2, n=72) |
| Makarska | 2.76 (-2.8, n=576) | 1.09 (-0.2, n=306) | 3.53 (-3.5, n=654) | 1.98 (-2.0, n=543) |
| Hvar | 0.88 (-0.3, n=575) | 0.78 (-0.0, n=305) | 0.81 (-0.5, n=652) | 1.19 (-0.7, n=542) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.40 (+0.6, n=316) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 25%, false 39%, 0.63 mm (n=630) | caught 60%, false 30%, 0.65 mm (n=288) | caught 89%, false 54%, 0.70 mm (n=745) | caught 53%, false 49%, 0.63 mm (n=690) |
| 0-24 h | caught 36%, false 33%, 0.71 mm (n=372) | caught 63%, false 25%, 0.55 mm (n=174) | caught 90%, false 54%, 0.73 mm (n=415) | caught 59%, false 44%, 0.63 mm (n=396) |
| 25-48 h | caught 7%, false 69%, 0.60 mm (n=186) | caught 59%, false 39%, 0.90 mm (n=84) | caught 92%, false 49%, 0.77 mm (n=228) | caught 50%, false 49%, 0.71 mm (n=207) |
| 49-72 h | caught 0%, false 100%, 0.26 mm (n=72) | caught 29%, false 50%, 0.51 mm (n=30) | caught 68%, false 74%, 0.45 mm (n=102) | caught 11%, false 92%, 0.44 mm (n=87) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.14 mm (n=2520) | caught 50%, false 32%, 1.08 mm (n=1170) | caught 87%, false 50%, 1.04 mm (n=2895) | caught 51%, false 39%, 1.07 mm (n=2715) |
| 0-24 h | caught 41%, false 29%, 1.34 mm (n=1320) | caught 51%, false 24%, 1.23 mm (n=630) | caught 85%, false 41%, 1.12 mm (n=1425) | caught 54%, false 30%, 1.21 mm (n=1380) |
| 25-48 h | caught 19%, false 57%, 1.09 mm (n=840) | caught 54%, false 39%, 0.99 mm (n=390) | caught 90%, false 51%, 1.13 mm (n=960) | caught 51%, false 45%, 1.14 mm (n=900) |
| 49-72 h | caught 10%, false 79%, 0.50 mm (n=360) | caught 25%, false 71%, 0.69 mm (n=150) | caught 82%, false 75%, 0.64 mm (n=510) | caught 28%, false 74%, 0.51 mm (n=435) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (+0.1, n=573) | 1.82 (+0.0, n=306) | 1.98 (-1.2, n=654) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
