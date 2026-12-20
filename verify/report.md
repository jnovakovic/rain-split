# Forecast check

Updated 2026-12-20T19:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.97 (+0.1, n=323) | 0.96 (-0.4, n=192) | 1.57 (-1.5, n=432) | 0.97 (-0.8, n=268) |
| 0-24 h | 0.96 (+0.1, n=302) | 0.95 (-0.4, n=171) | 1.60 (-1.5, n=366) | 0.97 (-0.8, n=258) |
| 25-48 h | 1.13 (+0.0, n=21) | 1.04 (-0.4, n=21) | 1.42 (-1.3, n=66) | 0.88 (-0.7, n=10) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.53 (+1.5, n=90) | 0.94 (+0.9, n=54) | 0.89 (-0.8, n=120) | 0.91 (-0.9, n=75) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.25 (-1.2, n=90) | 1.23 (-1.2, n=54) | 3.68 (-3.7, n=120) | 1.92 (-1.9, n=75) |
| Hvar | 0.32 (+0.1, n=89) | 0.63 (-0.6, n=53) | 0.57 (-0.5, n=118) | 0.36 (-0.1, n=74) |
| Komiža | 0.38 (+0.3, n=43) | 1.05 (-1.0, n=24) | 0.33 (-0.1, n=60) | 0.32 (+0.1, n=36) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 4%, false 50%, 0.20 mm (n=120) | caught 33%, false 64%, 0.24 mm (n=48) | caught 88%, false 78%, 0.52 mm (n=166) | caught 51%, false 69%, 0.30 mm (n=150) |
| 0-24 h | caught 4%, false 50%, 0.20 mm (n=120) | caught 33%, false 64%, 0.24 mm (n=48) | caught 94%, false 78%, 0.52 mm (n=154) | caught 56%, false 69%, 0.29 mm (n=144) |
| 25-48 h | – | – | caught 33%, false 83%, 0.55 mm (n=12) | caught 0%, false –, 0.32 mm (n=6) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 12%, false 38%, 1.29 mm (n=300) | caught 23%, false 30%, 1.35 mm (n=120) | caught 66%, false 36%, 0.95 mm (n=420) | caught 35%, false 33%, 1.19 mm (n=375) |
| 0-24 h | caught 12%, false 38%, 1.29 mm (n=300) | caught 23%, false 30%, 1.35 mm (n=120) | caught 70%, false 36%, 0.86 mm (n=390) | caught 37%, false 34%, 1.09 mm (n=360) |
| 25-48 h | – | – | caught 35%, false 33%, 2.12 mm (n=30) | caught 7%, false 0%, 3.45 mm (n=15) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.49 (-0.5, n=90) | 2.63 (-1.0, n=54) | 3.76 (-3.1, n=120) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
