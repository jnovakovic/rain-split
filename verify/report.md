# Forecast check

Updated 2026-12-29T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=8492) | 1.15 (+0.1, n=4307) | 2.50 (-2.0, n=9048) | 1.62 (-1.2, n=8631) |
| 0-24 h | 1.99 (-0.1, n=3174) | 1.07 (-0.0, n=1607) | 2.29 (-1.8, n=3250) | 1.33 (-1.0, n=3130) |
| 25-48 h | 2.10 (-0.1, n=2831) | 1.13 (+0.1, n=1436) | 2.53 (-2.0, n=2917) | 1.46 (-1.0, n=2787) |
| 49-72 h | 2.20 (+0.1, n=2487) | 1.27 (+0.3, n=1264) | 2.71 (-2.2, n=2881) | 2.14 (-1.6, n=2714) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=2376) | 0.92 (+0.6, n=1206) | 1.73 (-1.7, n=2529) | 1.65 (-1.4, n=2418) |
| Sinj | 2.14 (-1.0, n=294) | 1.88 (-0.5, n=150) | 3.42 (-3.3, n=317) | 1.99 (-0.6, n=294) |
| Makarska | 3.00 (-3.0, n=2376) | 1.28 (-0.1, n=1206) | 4.74 (-4.7, n=2529) | 2.09 (-2.0, n=2418) |
| Hvar | 1.08 (-0.0, n=2375) | 1.06 (-0.1, n=1205) | 1.19 (-0.6, n=2527) | 1.28 (-0.8, n=2417) |
| Komiža | 2.03 (+1.5, n=1071) | 1.35 (+0.0, n=540) | 1.90 (+0.8, n=1146) | 1.18 (+0.0, n=1084) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.10 mm (n=4473) | caught 61%, false 42%, 0.12 mm (n=2206) | caught 90%, false 64%, 0.14 mm (n=4754) | caught 52%, false 55%, 0.11 mm (n=4693) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1660) | caught 63%, false 33%, 0.16 mm (n=818) | caught 91%, false 62%, 0.21 mm (n=1700) | caught 59%, false 48%, 0.17 mm (n=1684) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1474) | caught 61%, false 50%, 0.14 mm (n=728) | caught 93%, false 61%, 0.14 mm (n=1516) | caught 51%, false 56%, 0.12 mm (n=1495) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1339) | caught 33%, false 70%, 0.05 mm (n=660) | caught 72%, false 82%, 0.06 mm (n=1538) | caught 12%, false 92%, 0.03 mm (n=1514) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.25 mm (n=11520) | caught 44%, false 35%, 0.24 mm (n=5670) | caught 78%, false 52%, 0.26 mm (n=12270) | caught 45%, false 41%, 0.25 mm (n=12090) |
| 0-24 h | caught 38%, false 29%, 0.41 mm (n=4320) | caught 48%, false 26%, 0.37 mm (n=2130) | caught 81%, false 43%, 0.37 mm (n=4425) | caught 50%, false 31%, 0.39 mm (n=4380) |
| 25-48 h | caught 17%, false 57%, 0.25 mm (n=3840) | caught 45%, false 40%, 0.21 mm (n=1890) | caught 81%, false 53%, 0.28 mm (n=3960) | caught 45%, false 46%, 0.27 mm (n=3900) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3360) | caught 12%, false 82%, 0.09 mm (n=1650) | caught 52%, false 79%, 0.10 mm (n=3885) | caught 16%, false 79%, 0.07 mm (n=3810) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.99 (-1.0, n=2229) | 1.87 (-1.1, n=1206) | 1.87 (-1.3, n=2529) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
