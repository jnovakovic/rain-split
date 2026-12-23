# Forecast check

Updated 2026-12-23T18:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.84 (-0.3, n=2924) | 1.12 (+0.3, n=1523) | 1.82 (-1.4, n=3231) | 1.37 (-1.0, n=2840) |
| 0-24 h | 1.60 (-0.3, n=1318) | 0.98 (+0.1, n=679) | 1.68 (-1.3, n=1386) | 1.19 (-0.9, n=1274) |
| 25-48 h | 1.94 (-0.5, n=975) | 1.04 (+0.3, n=508) | 1.86 (-1.4, n=1061) | 1.42 (-1.0, n=931) |
| 49-72 h | 2.18 (-0.1, n=631) | 1.53 (+1.0, n=336) | 2.02 (-1.5, n=784) | 1.68 (-0.9, n=635) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.84 (+1.8, n=816) | 1.32 (+1.3, n=426) | 0.86 (-0.8, n=901) | 0.92 (-0.4, n=794) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.78 (-2.8, n=816) | 1.14 (-0.1, n=426) | 3.69 (-3.7, n=901) | 1.97 (-1.9, n=794) |
| Hvar | 0.99 (-0.5, n=815) | 0.83 (-0.0, n=425) | 0.91 (-0.6, n=899) | 1.29 (-0.9, n=793) |
| Komiža | 1.70 (+0.9, n=375) | 1.30 (+0.1, n=192) | 1.65 (+0.7, n=417) | 1.27 (-0.2, n=362) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.34 mm (n=1353) | caught 61%, false 40%, 0.41 mm (n=646) | caught 90%, false 64%, 0.43 mm (n=1498) | caught 52%, false 55%, 0.35 mm (n=1445) |
| 0-24 h | caught 36%, false 44%, 0.48 mm (n=620) | caught 63%, false 30%, 0.43 mm (n=298) | caught 91%, false 61%, 0.53 mm (n=656) | caught 59%, false 48%, 0.44 mm (n=644) |
| 25-48 h | caught 10%, false 72%, 0.32 mm (n=434) | caught 61%, false 50%, 0.49 mm (n=208) | caught 93%, false 60%, 0.45 mm (n=476) | caught 51%, false 56%, 0.39 mm (n=455) |
| 49-72 h | caught 11%, false 60%, 0.08 mm (n=299) | caught 33%, false 70%, 0.23 mm (n=140) | caught 72%, false 82%, 0.23 mm (n=366) | caught 12%, false 91%, 0.15 mm (n=346) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.77 mm (n=3720) | caught 50%, false 35%, 0.73 mm (n=1770) | caught 87%, false 52%, 0.74 mm (n=4130) | caught 51%, false 40%, 0.74 mm (n=3970) |
| 0-24 h | caught 41%, false 29%, 1.03 mm (n=1720) | caught 51%, false 25%, 0.93 mm (n=830) | caught 85%, false 42%, 0.89 mm (n=1815) | caught 54%, false 30%, 0.94 mm (n=1780) |
| 25-48 h | caught 19%, false 57%, 0.74 mm (n=1240) | caught 54%, false 40%, 0.66 mm (n=590) | caught 90%, false 53%, 0.81 mm (n=1360) | caught 51%, false 45%, 0.79 mm (n=1300) |
| 49-72 h | caught 10%, false 80%, 0.24 mm (n=760) | caught 25%, false 82%, 0.38 mm (n=350) | caught 82%, false 78%, 0.36 mm (n=955) | caught 28%, false 78%, 0.26 mm (n=890) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.81 (+0.0, n=799) | 1.67 (-0.1, n=426) | 1.74 (-1.0, n=901) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
