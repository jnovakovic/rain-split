# Forecast check

Updated 2026-12-23T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.83 (-0.3, n=2432) | 1.08 (+0.4, n=1277) | 1.80 (-1.4, n=2713) | 1.38 (-0.9, n=2330) |
| 0-24 h | 1.57 (-0.3, n=1154) | 0.94 (+0.1, n=597) | 1.64 (-1.3, n=1219) | 1.21 (-0.9, n=1110) |
| 25-48 h | 1.94 (-0.5, n=811) | 0.98 (+0.3, n=426) | 1.83 (-1.4, n=897) | 1.40 (-1.0, n=767) |
| 49-72 h | 2.29 (-0.1, n=467) | 1.57 (+1.1, n=254) | 2.07 (-1.6, n=597) | 1.76 (-0.9, n=453) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=684) | 1.30 (+1.3, n=360) | 0.91 (-0.8, n=762) | 0.94 (-0.3, n=657) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.71 (-2.7, n=100) | 1.31 (-0.7, n=85) |
| Makarska | 2.84 (-2.8, n=684) | 1.12 (-0.0, n=360) | 3.71 (-3.7, n=762) | 1.98 (-1.9, n=657) |
| Hvar | 0.91 (-0.3, n=683) | 0.80 (+0.1, n=359) | 0.79 (-0.5, n=760) | 1.29 (-0.9, n=656) |
| Komiža | 1.62 (+0.9, n=291) | 1.13 (-0.0, n=150) | 1.47 (+0.7, n=329) | 1.22 (-0.2, n=275) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.42 mm (n=1089) | caught 61%, false 40%, 0.51 mm (n=514) | caught 90%, false 64%, 0.53 mm (n=1220) | caught 52%, false 55%, 0.44 mm (n=1171) |
| 0-24 h | caught 36%, false 44%, 0.56 mm (n=532) | caught 63%, false 30%, 0.50 mm (n=254) | caught 91%, false 61%, 0.62 mm (n=566) | caught 59%, false 48%, 0.51 mm (n=556) |
| 25-48 h | caught 10%, false 72%, 0.40 mm (n=346) | caught 61%, false 50%, 0.63 mm (n=164) | caught 93%, false 60%, 0.55 mm (n=388) | caught 51%, false 56%, 0.49 mm (n=367) |
| 49-72 h | caught 11%, false 60%, 0.12 mm (n=211) | caught 33%, false 70%, 0.34 mm (n=96) | caught 72%, false 82%, 0.32 mm (n=266) | caught 12%, false 91%, 0.21 mm (n=248) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.94 mm (n=3060) | caught 50%, false 35%, 0.90 mm (n=1440) | caught 87%, false 52%, 0.89 mm (n=3435) | caught 51%, false 40%, 0.89 mm (n=3285) |
| 0-24 h | caught 41%, false 29%, 1.18 mm (n=1500) | caught 51%, false 25%, 1.08 mm (n=720) | caught 85%, false 42%, 1.01 mm (n=1590) | caught 54%, false 30%, 1.07 mm (n=1560) |
| 25-48 h | caught 19%, false 57%, 0.90 mm (n=1020) | caught 54%, false 40%, 0.81 mm (n=480) | caught 90%, false 53%, 0.96 mm (n=1140) | caught 51%, false 45%, 0.95 mm (n=1080) |
| 49-72 h | caught 10%, false 80%, 0.33 mm (n=540) | caught 25%, false 81%, 0.55 mm (n=240) | caught 82%, false 78%, 0.48 mm (n=705) | caught 28%, false 77%, 0.36 mm (n=645) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.87 (+0.0, n=678) | 1.73 (-0.1, n=360) | 1.85 (-1.1, n=762) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
