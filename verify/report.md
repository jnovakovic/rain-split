# Forecast check

Updated 2026-12-22T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.66 (-0.4, n=1940) | 1.06 (+0.2, n=1031) | 1.69 (-1.4, n=2199) | 1.34 (-0.9, n=1818) |
| 0-24 h | 1.41 (-0.3, n=990) | 0.96 (-0.0, n=515) | 1.56 (-1.3, n=1054) | 1.17 (-0.9, n=946) |
| 25-48 h | 1.79 (-0.6, n=647) | 0.99 (+0.2, n=344) | 1.71 (-1.4, n=733) | 1.37 (-0.9, n=603) |
| 49-72 h | 2.20 (-0.3, n=303) | 1.50 (+0.8, n=172) | 2.03 (-1.6, n=412) | 1.83 (-0.6, n=269) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.52 (+1.5, n=540) | 1.31 (+1.3, n=288) | 0.84 (-0.7, n=612) | 1.00 (-0.4, n=507) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.67 (-2.7, n=540) | 1.13 (-0.3, n=288) | 3.47 (-3.5, n=612) | 1.92 (-1.9, n=507) |
| Hvar | 0.90 (-0.3, n=539) | 0.76 (-0.1, n=287) | 0.83 (-0.6, n=610) | 1.15 (-0.6, n=506) |
| Komiža | 1.42 (+0.6, n=255) | 1.06 (-0.2, n=132) | 1.28 (+0.5, n=290) | 1.23 (-0.2, n=238) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 25%, false 39%, 0.67 mm (n=594) | caught 60%, false 30%, 0.69 mm (n=270) | caught 90%, false 54%, 0.74 mm (n=703) | caught 53%, false 49%, 0.67 mm (n=654) |
| 0-24 h | caught 36%, false 33%, 0.74 mm (n=360) | caught 63%, false 25%, 0.57 mm (n=168) | caught 91%, false 54%, 0.75 mm (n=400) | caught 59%, false 44%, 0.65 mm (n=384) |
| 25-48 h | caught 7%, false 69%, 0.65 mm (n=174) | caught 59%, false 39%, 0.97 mm (n=78) | caught 92%, false 48%, 0.81 mm (n=216) | caught 50%, false 49%, 0.75 mm (n=195) |
| 49-72 h | caught 0%, false 100%, 0.31 mm (n=60) | caught 29%, false 50%, 0.63 mm (n=24) | caught 68%, false 74%, 0.53 mm (n=87) | caught 11%, false 91%, 0.51 mm (n=75) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.22 mm (n=2340) | caught 51%, false 32%, 1.17 mm (n=1080) | caught 87%, false 49%, 1.12 mm (n=2685) | caught 52%, false 39%, 1.15 mm (n=2535) |
| 0-24 h | caught 41%, false 29%, 1.40 mm (n=1260) | caught 51%, false 24%, 1.28 mm (n=600) | caught 86%, false 40%, 1.18 mm (n=1350) | caught 54%, false 30%, 1.26 mm (n=1320) |
| 25-48 h | caught 19%, false 57%, 1.18 mm (n=780) | caught 55%, false 39%, 1.08 mm (n=360) | caught 91%, false 51%, 1.21 mm (n=900) | caught 52%, false 45%, 1.22 mm (n=840) |
| 49-72 h | caught 11%, false 78%, 0.59 mm (n=300) | caught 27%, false 71%, 0.86 mm (n=120) | caught 87%, false 74%, 0.74 mm (n=435) | caught 29%, false 72%, 0.59 mm (n=375) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (+0.1, n=540) | 1.89 (+0.0, n=288) | 2.07 (-1.3, n=612) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
