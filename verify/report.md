# Forecast check

Updated 2026-12-22T13:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.56 (-0.3, n=1688) | 1.04 (+0.3, n=905) | 1.57 (-1.2, n=1933) | 1.19 (-0.6, n=1556) |
| 0-24 h | 1.32 (-0.2, n=906) | 0.95 (+0.0, n=473) | 1.49 (-1.2, n=967) | 1.08 (-0.8, n=862) |
| 25-48 h | 1.71 (-0.5, n=563) | 0.98 (+0.3, n=302) | 1.58 (-1.2, n=649) | 1.27 (-0.8, n=519) |
| 49-72 h | 2.14 (+0.1, n=219) | 1.55 (+1.1, n=130) | 1.79 (-1.3, n=317) | 1.50 (+0.3, n=175) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.54 (+1.5, n=468) | 1.35 (+1.3, n=252) | 0.77 (-0.6, n=537) | 0.92 (-0.2, n=432) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.55 (-2.5, n=63) | 0.69 (-0.6, n=48) |
| Makarska | 2.42 (-2.4, n=468) | 1.10 (-0.2, n=252) | 3.29 (-3.3, n=537) | 1.75 (-1.7, n=432) |
| Hvar | 0.86 (-0.2, n=467) | 0.74 (-0.0, n=251) | 0.73 (-0.5, n=535) | 0.98 (-0.4, n=431) |
| Komiža | 1.33 (+0.6, n=231) | 1.02 (-0.2, n=120) | 1.16 (+0.6, n=261) | 1.16 (-0.0, n=213) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.76 mm (n=522) | caught 63%, false 30%, 0.80 mm (n=234) | caught 92%, false 51%, 0.80 mm (n=628) | caught 56%, false 47%, 0.74 mm (n=579) |
| 0-24 h | caught 37%, false 33%, 0.79 mm (n=336) | caught 64%, false 25%, 0.61 mm (n=156) | caught 93%, false 53%, 0.79 mm (n=376) | caught 61%, false 44%, 0.70 mm (n=360) |
| 25-48 h | caught 7%, false 69%, 0.75 mm (n=150) | caught 63%, false 39%, 1.15 mm (n=66) | caught 94%, false 44%, 0.88 mm (n=192) | caught 52%, false 49%, 0.86 mm (n=171) |
| 49-72 h | caught 0%, false 100%, 0.51 mm (n=36) | caught 40%, false 50%, 1.24 mm (n=12) | caught 83%, false 64%, 0.65 mm (n=60) | caught 15%, false 85%, 0.71 mm (n=48) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 38%, 1.44 mm (n=1980) | caught 51%, false 31%, 1.40 mm (n=900) | caught 87%, false 43%, 1.26 mm (n=2310) | caught 52%, false 37%, 1.34 mm (n=2160) |
| 0-24 h | caught 41%, false 29%, 1.55 mm (n=1140) | caught 51%, false 24%, 1.42 mm (n=540) | caught 86%, false 36%, 1.27 mm (n=1230) | caught 54%, false 30%, 1.39 mm (n=1200) |
| 25-48 h | caught 19%, false 57%, 1.39 mm (n=660) | caught 55%, false 38%, 1.29 mm (n=300) | caught 91%, false 45%, 1.35 mm (n=780) | caught 52%, false 45%, 1.42 mm (n=720) |
| 49-72 h | caught 11%, false 76%, 0.95 mm (n=180) | caught 27%, false 67%, 1.67 mm (n=60) | caught 87%, false 66%, 0.96 mm (n=300) | caught 29%, false 62%, 0.88 mm (n=240) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.15 (+0.2, n=468) | 2.02 (-0.0, n=252) | 2.26 (-1.4, n=537) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
