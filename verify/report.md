# Forecast check

Updated 2026-12-23T06:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.82 (-0.4, n=2372) | 1.07 (+0.3, n=1247) | 1.78 (-1.4, n=2658) | 1.38 (-1.0, n=2265) |
| 0-24 h | 1.55 (-0.3, n=1134) | 0.94 (+0.1, n=587) | 1.63 (-1.3, n=1204) | 1.21 (-0.9, n=1090) |
| 25-48 h | 1.93 (-0.6, n=791) | 0.97 (+0.3, n=416) | 1.81 (-1.5, n=877) | 1.40 (-1.0, n=747) |
| 49-72 h | 2.28 (-0.1, n=447) | 1.54 (+1.0, n=244) | 2.05 (-1.6, n=577) | 1.78 (-0.9, n=428) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.83 (+1.8, n=672) | 1.31 (+1.3, n=354) | 0.89 (-0.8, n=751) | 0.95 (-0.3, n=644) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=89) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=672) | 1.12 (-0.1, n=354) | 3.68 (-3.7, n=751) | 1.97 (-1.9, n=644) |
| Hvar | 0.92 (-0.4, n=671) | 0.79 (+0.1, n=353) | 0.79 (-0.5, n=749) | 1.30 (-0.9, n=643) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.41 (+0.7, n=318) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.43 mm (n=1065) | caught 61%, false 40%, 0.52 mm (n=502) | caught 90%, false 64%, 0.54 mm (n=1198) | caught 52%, false 55%, 0.45 mm (n=1145) |
| 0-24 h | caught 36%, false 44%, 0.57 mm (n=524) | caught 63%, false 30%, 0.51 mm (n=250) | caught 91%, false 61%, 0.62 mm (n=560) | caught 59%, false 48%, 0.51 mm (n=548) |
| 25-48 h | caught 10%, false 72%, 0.41 mm (n=338) | caught 61%, false 50%, 0.64 mm (n=160) | caught 93%, false 60%, 0.56 mm (n=380) | caught 51%, false 56%, 0.50 mm (n=359) |
| 49-72 h | caught 11%, false 60%, 0.12 mm (n=203) | caught 33%, false 70%, 0.35 mm (n=92) | caught 72%, false 82%, 0.33 mm (n=258) | caught 12%, false 91%, 0.22 mm (n=238) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.95 mm (n=3000) | caught 50%, false 34%, 0.92 mm (n=1410) | caught 87%, false 52%, 0.90 mm (n=3380) | caught 51%, false 40%, 0.91 mm (n=3220) |
| 0-24 h | caught 41%, false 29%, 1.19 mm (n=1480) | caught 51%, false 25%, 1.09 mm (n=710) | caught 85%, false 42%, 1.02 mm (n=1575) | caught 54%, false 30%, 1.08 mm (n=1540) |
| 25-48 h | caught 19%, false 57%, 0.92 mm (n=1000) | caught 54%, false 40%, 0.83 mm (n=470) | caught 90%, false 53%, 0.98 mm (n=1120) | caught 51%, false 45%, 0.97 mm (n=1060) |
| 49-72 h | caught 10%, false 80%, 0.35 mm (n=520) | caught 25%, false 81%, 0.56 mm (n=230) | caught 82%, false 78%, 0.49 mm (n=685) | caught 28%, false 77%, 0.37 mm (n=620) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.87 (+0.1, n=666) | 1.73 (-0.1, n=354) | 1.86 (-1.1, n=751) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
