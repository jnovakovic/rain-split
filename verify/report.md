# Forecast check

Updated 2026-12-23T03:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.79 (-0.4, n=2264) | 1.06 (+0.3, n=1193) | 1.76 (-1.4, n=2556) | 1.38 (-1.0, n=2151) |
| 0-24 h | 1.53 (-0.3, n=1098) | 0.94 (+0.0, n=569) | 1.62 (-1.3, n=1177) | 1.21 (-0.9, n=1054) |
| 25-48 h | 1.91 (-0.6, n=755) | 0.96 (+0.2, n=398) | 1.77 (-1.4, n=841) | 1.41 (-1.0, n=711) |
| 49-72 h | 2.28 (-0.2, n=411) | 1.52 (+1.0, n=226) | 2.04 (-1.6, n=538) | 1.82 (-0.9, n=386) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.74 (+1.7, n=636) | 1.30 (+1.3, n=336) | 0.86 (-0.8, n=717) | 0.97 (-0.3, n=606) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=89) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=636) | 1.10 (-0.1, n=336) | 3.62 (-3.6, n=717) | 2.00 (-2.0, n=606) |
| Hvar | 0.91 (-0.3, n=635) | 0.79 (+0.0, n=335) | 0.81 (-0.5, n=715) | 1.27 (-0.8, n=605) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.41 (+0.7, n=318) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.46 mm (n=993) | caught 61%, false 40%, 0.56 mm (n=466) | caught 90%, false 64%, 0.57 mm (n=1130) | caught 52%, false 55%, 0.48 mm (n=1069) |
| 0-24 h | caught 36%, false 44%, 0.59 mm (n=500) | caught 63%, false 30%, 0.53 mm (n=238) | caught 91%, false 61%, 0.64 mm (n=542) | caught 59%, false 48%, 0.54 mm (n=524) |
| 25-48 h | caught 10%, false 72%, 0.45 mm (n=314) | caught 61%, false 50%, 0.70 mm (n=148) | caught 93%, false 60%, 0.60 mm (n=356) | caught 51%, false 56%, 0.54 mm (n=335) |
| 49-72 h | caught 11%, false 60%, 0.14 mm (n=179) | caught 33%, false 70%, 0.40 mm (n=80) | caught 72%, false 82%, 0.36 mm (n=232) | caught 12%, false 91%, 0.25 mm (n=210) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.02 mm (n=2820) | caught 50%, false 33%, 0.97 mm (n=1320) | caught 87%, false 51%, 0.94 mm (n=3210) | caught 51%, false 40%, 0.96 mm (n=3030) |
| 0-24 h | caught 41%, false 29%, 1.24 mm (n=1420) | caught 51%, false 25%, 1.14 mm (n=680) | caught 85%, false 42%, 1.05 mm (n=1530) | caught 54%, false 30%, 1.13 mm (n=1480) |
| 25-48 h | caught 19%, false 57%, 0.98 mm (n=940) | caught 54%, false 40%, 0.89 mm (n=440) | caught 90%, false 52%, 1.03 mm (n=1060) | caught 51%, false 45%, 1.02 mm (n=1000) |
| 49-72 h | caught 10%, false 80%, 0.39 mm (n=460) | caught 25%, false 77%, 0.57 mm (n=200) | caught 82%, false 77%, 0.53 mm (n=620) | caught 28%, false 76%, 0.41 mm (n=550) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (+0.1, n=630) | 1.74 (+0.0, n=336) | 1.89 (-1.1, n=717) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
