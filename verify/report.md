# Forecast check

Updated 2026-12-20T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.93 (+0.0, n=288) | 0.96 (-0.5, n=171) | 1.59 (-1.6, n=397) | 1.01 (-0.9, n=233) |
| 0-24 h | 0.92 (+0.0, n=274) | 0.95 (-0.4, n=157) | 1.62 (-1.6, n=345) | 1.01 (-0.9, n=230) |
| 25-48 h | 1.04 (-0.3, n=14) | 1.09 (-0.7, n=14) | 1.44 (-1.4, n=52) | 1.40 (-1.4, n=3) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.46 (+1.5, n=80) | 0.85 (+0.8, n=48) | 0.96 (-0.9, n=110) | 1.01 (-1.0, n=65) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.27 (-1.2, n=80) | 1.23 (-1.2, n=48) | 3.69 (-3.7, n=110) | 1.96 (-2.0, n=65) |
| Hvar | 0.26 (+0.0, n=79) | 0.69 (-0.7, n=47) | 0.59 (-0.6, n=108) | 0.39 (-0.2, n=64) |
| Komiža | 0.31 (+0.2, n=38) | 1.13 (-1.1, n=21) | 0.30 (-0.2, n=55) | 0.27 (+0.0, n=31) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 0%, false 100%, 0.16 mm (n=104) | caught 50%, false 60%, 0.19 mm (n=40) | caught 92%, false 81%, 0.51 mm (n=150) | caught 68%, false 70%, 0.27 mm (n=130) |
| 0-24 h | caught 0%, false 100%, 0.16 mm (n=104) | caught 50%, false 60%, 0.19 mm (n=40) | caught 96%, false 80%, 0.51 mm (n=142) | caught 71%, false 70%, 0.27 mm (n=128) |
| 25-48 h | – | – | caught 0%, false 100%, 0.48 mm (n=8) | caught 0%, false –, 0.05 mm (n=2) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 13%, false 42%, 0.89 mm (n=260) | caught 23%, false 35%, 0.84 mm (n=100) | caught 67%, false 39%, 0.68 mm (n=380) | caught 39%, false 36%, 0.77 mm (n=325) |
| 0-24 h | caught 13%, false 42%, 0.89 mm (n=260) | caught 23%, false 35%, 0.84 mm (n=100) | caught 69%, false 39%, 0.65 mm (n=360) | caught 40%, false 36%, 0.75 mm (n=320) |
| 25-48 h | – | – | caught 31%, false 50%, 1.29 mm (n=20) | caught 20%, false 0%, 2.45 mm (n=5) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.42 (-0.9, n=80) | 2.64 (-1.3, n=48) | 3.86 (-3.3, n=110) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
