# Forecast check

Updated 2026-12-20T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.91 (+0.0, n=273) | 0.95 (-0.5, n=162) | 1.59 (-1.6, n=382) | 0.99 (-0.9, n=218) |
| 0-24 h | 0.91 (+0.1, n=262) | 0.94 (-0.4, n=151) | 1.61 (-1.6, n=336) | 0.99 (-0.9, n=218) |
| 25-48 h | 0.99 (-0.4, n=11) | 1.06 (-0.7, n=11) | 1.39 (-1.4, n=46) | – |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.46 (+1.5, n=75) | 0.85 (+0.8, n=45) | 0.98 (-0.9, n=105) | 1.03 (-1.0, n=60) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.22 (-1.2, n=75) | 1.18 (-1.1, n=45) | 3.66 (-3.7, n=105) | 1.91 (-1.9, n=60) |
| Hvar | 0.27 (+0.0, n=74) | 0.69 (-0.7, n=44) | 0.60 (-0.6, n=103) | 0.38 (-0.1, n=59) |
| Komiža | 0.31 (+0.2, n=38) | 1.13 (-1.1, n=21) | 0.30 (-0.2, n=55) | 0.27 (+0.0, n=31) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 0%, false 100%, 0.17 mm (n=96) | caught 67%, false 60%, 0.21 mm (n=36) | caught 100%, false 81%, 0.51 mm (n=142) | caught 85%, false 70%, 0.29 mm (n=120) |
| 0-24 h | caught 0%, false 100%, 0.17 mm (n=96) | caught 67%, false 60%, 0.21 mm (n=36) | caught 100%, false 81%, 0.51 mm (n=136) | caught 85%, false 70%, 0.29 mm (n=120) |
| 25-48 h | – | – | caught –, false 100%, 0.53 mm (n=6) | – |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 14%, false 43%, 0.76 mm (n=240) | caught 28%, false 35%, 0.66 mm (n=90) | caught 67%, false 42%, 0.60 mm (n=360) | caught 42%, false 38%, 0.63 mm (n=300) |
| 0-24 h | caught 14%, false 43%, 0.76 mm (n=240) | caught 28%, false 35%, 0.66 mm (n=90) | caught 69%, false 41%, 0.59 mm (n=345) | caught 42%, false 38%, 0.63 mm (n=300) |
| 25-48 h | – | – | caught 25%, false 67%, 0.93 mm (n=15) | – |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.36 (-1.2, n=75) | 2.55 (-1.7, n=45) | 3.93 (-3.6, n=105) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
