# Forecast check

Updated 2026-12-23T05:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.81 (-0.4, n=2336) | 1.06 (+0.3, n=1229) | 1.77 (-1.4, n=2625) | 1.39 (-1.0, n=2226) |
| 0-24 h | 1.55 (-0.3, n=1122) | 0.94 (+0.1, n=581) | 1.63 (-1.3, n=1195) | 1.21 (-0.9, n=1078) |
| 25-48 h | 1.93 (-0.6, n=779) | 0.97 (+0.3, n=410) | 1.80 (-1.4, n=865) | 1.41 (-1.0, n=735) |
| 49-72 h | 2.28 (-0.1, n=435) | 1.53 (+1.0, n=238) | 2.05 (-1.6, n=565) | 1.80 (-0.9, n=413) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.80 (+1.8, n=660) | 1.31 (+1.3, n=348) | 0.88 (-0.8, n=740) | 0.96 (-0.3, n=631) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=89) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=660) | 1.11 (-0.1, n=348) | 3.66 (-3.7, n=740) | 1.98 (-2.0, n=631) |
| Hvar | 0.92 (-0.4, n=659) | 0.78 (+0.0, n=347) | 0.80 (-0.5, n=738) | 1.30 (-0.9, n=630) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.41 (+0.7, n=318) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.44 mm (n=1041) | caught 61%, false 40%, 0.53 mm (n=490) | caught 90%, false 64%, 0.55 mm (n=1176) | caught 52%, false 55%, 0.46 mm (n=1119) |
| 0-24 h | caught 36%, false 44%, 0.57 mm (n=516) | caught 63%, false 30%, 0.51 mm (n=246) | caught 91%, false 61%, 0.63 mm (n=554) | caught 59%, false 48%, 0.52 mm (n=540) |
| 25-48 h | caught 10%, false 72%, 0.42 mm (n=330) | caught 61%, false 50%, 0.66 mm (n=156) | caught 93%, false 60%, 0.57 mm (n=372) | caught 51%, false 56%, 0.51 mm (n=351) |
| 49-72 h | caught 11%, false 60%, 0.13 mm (n=195) | caught 33%, false 70%, 0.37 mm (n=88) | caught 72%, false 82%, 0.34 mm (n=250) | caught 12%, false 91%, 0.23 mm (n=228) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.97 mm (n=2940) | caught 50%, false 34%, 0.94 mm (n=1380) | caught 87%, false 52%, 0.91 mm (n=3325) | caught 51%, false 40%, 0.92 mm (n=3155) |
| 0-24 h | caught 41%, false 29%, 1.21 mm (n=1460) | caught 51%, false 25%, 1.11 mm (n=700) | caught 85%, false 42%, 1.03 mm (n=1560) | caught 54%, false 30%, 1.10 mm (n=1520) |
| 25-48 h | caught 19%, false 57%, 0.94 mm (n=980) | caught 54%, false 40%, 0.85 mm (n=460) | caught 90%, false 53%, 1.00 mm (n=1100) | caught 51%, false 45%, 0.98 mm (n=1040) |
| 49-72 h | caught 10%, false 80%, 0.36 mm (n=500) | caught 25%, false 80%, 0.57 mm (n=220) | caught 82%, false 77%, 0.50 mm (n=665) | caught 28%, false 77%, 0.38 mm (n=595) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.87 (+0.1, n=654) | 1.73 (-0.0, n=348) | 1.87 (-1.1, n=740) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
