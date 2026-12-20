# Forecast check

Updated 2026-12-20T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.95 (+0.1, n=303) | 0.96 (-0.4, n=180) | 1.59 (-1.5, n=412) | 0.99 (-0.9, n=248) |
| 0-24 h | 0.94 (+0.1, n=286) | 0.95 (-0.4, n=163) | 1.61 (-1.6, n=354) | 0.99 (-0.9, n=242) |
| 25-48 h | 1.11 (-0.1, n=17) | 1.08 (-0.5, n=17) | 1.44 (-1.4, n=58) | 1.03 (-1.0, n=6) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.50 (+1.5, n=85) | 0.90 (+0.9, n=51) | 0.92 (-0.9, n=115) | 0.96 (-0.9, n=70) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.25 (-1.2, n=85) | 1.22 (-1.2, n=51) | 3.68 (-3.7, n=115) | 1.93 (-1.9, n=70) |
| Hvar | 0.30 (+0.1, n=84) | 0.66 (-0.6, n=50) | 0.58 (-0.5, n=113) | 0.37 (-0.1, n=69) |
| Komiža | 0.31 (+0.2, n=38) | 1.13 (-1.1, n=21) | 0.30 (-0.2, n=55) | 0.27 (+0.0, n=31) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 4%, false 50%, 0.22 mm (n=112) | caught 33%, false 60%, 0.25 mm (n=44) | caught 88%, false 77%, 0.53 mm (n=158) | caught 51%, false 68%, 0.31 mm (n=140) |
| 0-24 h | caught 4%, false 50%, 0.22 mm (n=112) | caught 33%, false 60%, 0.25 mm (n=44) | caught 94%, false 77%, 0.52 mm (n=148) | caught 56%, false 68%, 0.31 mm (n=136) |
| 25-48 h | – | – | caught 33%, false 80%, 0.60 mm (n=10) | caught 0%, false –, 0.48 mm (n=4) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 13%, false 39%, 1.06 mm (n=280) | caught 22%, false 33%, 1.06 mm (n=110) | caught 67%, false 37%, 0.79 mm (n=400) | caught 37%, false 35%, 0.95 mm (n=350) |
| 0-24 h | caught 13%, false 39%, 1.06 mm (n=280) | caught 22%, false 33%, 1.06 mm (n=110) | caught 69%, false 37%, 0.73 mm (n=375) | caught 38%, false 35%, 0.90 mm (n=340) |
| 25-48 h | – | – | caught 33%, false 40%, 1.67 mm (n=25) | caught 10%, false 0%, 2.88 mm (n=10) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.55 (-0.6, n=85) | 2.71 (-1.0, n=51) | 3.79 (-3.1, n=115) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
