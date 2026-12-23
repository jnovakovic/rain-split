# Forecast check

Updated 2026-12-23T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.83 (-0.3, n=2775) | 1.13 (+0.3, n=1451) | 1.82 (-1.4, n=3064) | 1.38 (-0.9, n=2690) |
| 0-24 h | 1.59 (-0.3, n=1265) | 0.99 (+0.1, n=655) | 1.67 (-1.3, n=1321) | 1.20 (-0.9, n=1226) |
| 25-48 h | 1.93 (-0.5, n=927) | 1.04 (+0.3, n=484) | 1.86 (-1.4, n=1013) | 1.41 (-1.0, n=883) |
| 49-72 h | 2.19 (-0.1, n=583) | 1.57 (+1.0, n=312) | 2.05 (-1.5, n=730) | 1.70 (-0.9, n=581) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.81 (+1.8, n=767) | 1.31 (+1.3, n=402) | 0.89 (-0.8, n=848) | 0.90 (-0.3, n=744) |
| Sinj | 1.54 (-1.1, n=101) | 1.10 (-0.3, n=54) | 2.45 (-2.4, n=112) | 1.31 (-0.5, n=97) |
| Makarska | 2.78 (-2.8, n=767) | 1.16 (-0.1, n=402) | 3.69 (-3.7, n=848) | 1.98 (-2.0, n=744) |
| Hvar | 1.01 (-0.5, n=766) | 0.84 (-0.0, n=401) | 0.90 (-0.6, n=846) | 1.31 (-0.9, n=743) |
| Komiža | 1.70 (+0.9, n=374) | 1.30 (+0.1, n=192) | 1.64 (+0.7, n=410) | 1.27 (-0.2, n=362) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.37 mm (n=1255) | caught 61%, false 40%, 0.44 mm (n=598) | caught 90%, false 64%, 0.47 mm (n=1392) | caught 52%, false 55%, 0.38 mm (n=1345) |
| 0-24 h | caught 36%, false 44%, 0.51 mm (n=586) | caught 63%, false 30%, 0.45 mm (n=282) | caught 91%, false 61%, 0.57 mm (n=618) | caught 59%, false 48%, 0.46 mm (n=612) |
| 25-48 h | caught 10%, false 72%, 0.35 mm (n=402) | caught 61%, false 50%, 0.54 mm (n=192) | caught 93%, false 60%, 0.48 mm (n=444) | caught 51%, false 56%, 0.42 mm (n=423) |
| 49-72 h | caught 11%, false 60%, 0.09 mm (n=267) | caught 33%, false 70%, 0.26 mm (n=124) | caught 72%, false 82%, 0.26 mm (n=330) | caught 12%, false 91%, 0.17 mm (n=310) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.82 mm (n=3475) | caught 50%, false 35%, 0.79 mm (n=1650) | caught 87%, false 52%, 0.79 mm (n=3865) | caught 51%, false 40%, 0.78 mm (n=3720) |
| 0-24 h | caught 41%, false 29%, 1.08 mm (n=1635) | caught 51%, false 25%, 0.98 mm (n=790) | caught 85%, false 42%, 0.94 mm (n=1720) | caught 54%, false 30%, 0.98 mm (n=1700) |
| 25-48 h | caught 19%, false 57%, 0.79 mm (n=1160) | caught 54%, false 40%, 0.71 mm (n=550) | caught 90%, false 53%, 0.86 mm (n=1280) | caught 51%, false 45%, 0.84 mm (n=1220) |
| 49-72 h | caught 10%, false 80%, 0.26 mm (n=680) | caught 25%, false 82%, 0.43 mm (n=310) | caught 82%, false 78%, 0.39 mm (n=865) | caught 28%, false 78%, 0.29 mm (n=800) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.82 (-0.1, n=754) | 1.69 (-0.2, n=402) | 1.79 (-1.1, n=848) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
