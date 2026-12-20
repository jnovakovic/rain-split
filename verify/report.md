# Forecast check

Updated 2026-12-20T15:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.91 (+0.1, n=258) | 0.94 (-0.4, n=153) | 1.58 (-1.5, n=367) | 0.98 (-0.8, n=206) |
| 0-24 h | 0.90 (+0.1, n=250) | 0.94 (-0.4, n=145) | 1.61 (-1.6, n=327) | 0.98 (-0.8, n=206) |
| 25-48 h | 1.00 (-0.4, n=8) | 1.09 (-0.8, n=8) | 1.33 (-1.3, n=40) | – |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.49 (+1.5, n=70) | 0.88 (+0.9, n=42) | 0.98 (-0.9, n=100) | 1.00 (-1.0, n=56) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.18 (-1.2, n=70) | 1.14 (-1.1, n=42) | 3.64 (-3.6, n=100) | 1.89 (-1.9, n=56) |
| Hvar | 0.27 (+0.0, n=69) | 0.69 (-0.7, n=41) | 0.60 (-0.6, n=98) | 0.40 (-0.1, n=55) |
| Komiža | 0.31 (+0.2, n=38) | 1.13 (-1.1, n=21) | 0.30 (-0.2, n=55) | 0.27 (+0.0, n=31) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 0%, false 100%, 0.19 mm (n=88) | caught 67%, false 60%, 0.23 mm (n=32) | caught 100%, false 81%, 0.51 mm (n=134) | caught 85%, false 70%, 0.31 mm (n=112) |
| 0-24 h | caught 0%, false 100%, 0.19 mm (n=88) | caught 67%, false 60%, 0.23 mm (n=32) | caught 100%, false 80%, 0.51 mm (n=130) | caught 85%, false 70%, 0.31 mm (n=112) |
| 25-48 h | – | – | caught –, false 100%, 0.53 mm (n=4) | – |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 15%, false 41%, 0.72 mm (n=220) | caught 31%, false 29%, 0.57 mm (n=80) | caught 68%, false 42%, 0.56 mm (n=340) | caught 45%, false 35%, 0.59 mm (n=280) |
| 0-24 h | caught 15%, false 41%, 0.72 mm (n=220) | caught 31%, false 29%, 0.57 mm (n=80) | caught 70%, false 41%, 0.55 mm (n=330) | caught 45%, false 35%, 0.59 mm (n=280) |
| 25-48 h | – | – | caught 20%, false 75%, 0.72 mm (n=10) | – |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.40 (-1.1, n=70) | 2.58 (-1.6, n=42) | 3.91 (-3.6, n=100) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
