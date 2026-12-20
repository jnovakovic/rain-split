# Forecast check

Updated 2026-12-20T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.00 (+0.2, n=413) | 0.94 (-0.3, n=237) | 1.54 (-1.4, n=543) | 0.91 (-0.7, n=346) |
| 0-24 h | 0.97 (+0.2, n=362) | 0.93 (-0.3, n=201) | 1.57 (-1.5, n=432) | 0.92 (-0.7, n=318) |
| 25-48 h | 1.23 (+0.5, n=51) | 0.99 (-0.2, n=36) | 1.42 (-1.2, n=111) | 0.80 (-0.3, n=28) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.66 (+1.7, n=114) | 1.10 (+1.1, n=66) | 0.76 (-0.7, n=150) | 0.81 (-0.6, n=96) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=21) | 0.73 (-0.6, n=13) |
| Makarska | 1.12 (-1.1, n=114) | 1.18 (-1.1, n=66) | 3.68 (-3.7, n=150) | 1.78 (-1.8, n=96) |
| Hvar | 0.38 (+0.2, n=113) | 0.57 (-0.5, n=65) | 0.51 (-0.5, n=148) | 0.35 (-0.1, n=95) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.48 (+0.1, n=74) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 10%, false 22%, 0.35 mm (n=160) | caught 43%, false 35%, 0.33 mm (n=64) | caught 93%, false 60%, 0.56 mm (n=218) | caught 33%, false 59%, 0.40 mm (n=192) |
| 0-24 h | caught 11%, false 22%, 0.34 mm (n=152) | caught 43%, false 35%, 0.33 mm (n=64) | caught 95%, false 64%, 0.56 mm (n=190) | caught 40%, false 59%, 0.38 mm (n=176) |
| 25-48 h | caught 0%, false –, 0.70 mm (n=8) | – | caught 84%, false 27%, 0.53 mm (n=28) | caught 0%, false –, 0.59 mm (n=16) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 18%, false 22%, 1.90 mm (n=400) | caught 31%, false 17%, 1.94 mm (n=160) | caught 76%, false 25%, 1.44 mm (n=550) | caught 33%, false 27%, 1.75 mm (n=480) |
| 0-24 h | caught 18%, false 22%, 1.78 mm (n=380) | caught 31%, false 17%, 1.94 mm (n=160) | caught 77%, false 28%, 1.21 mm (n=480) | caught 36%, false 28%, 1.58 mm (n=440) |
| 25-48 h | caught 5%, false 0%, 4.11 mm (n=20) | – | caught 70%, false 8%, 3.04 mm (n=70) | caught 8%, false 0%, 3.60 mm (n=40) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.55 (-0.2, n=114) | 2.54 (-0.7, n=66) | 3.59 (-2.8, n=150) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
