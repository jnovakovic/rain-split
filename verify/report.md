# Forecast check

Updated 2026-12-20T20:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.98 (+0.2, n=377) | 0.92 (-0.3, n=219) | 1.55 (-1.4, n=477) | 0.92 (-0.7, n=313) |
| 0-24 h | 0.95 (+0.1, n=338) | 0.92 (-0.3, n=189) | 1.58 (-1.5, n=384) | 0.93 (-0.7, n=294) |
| 25-48 h | 1.19 (+0.4, n=39) | 0.94 (-0.3, n=30) | 1.41 (-1.1, n=93) | 0.78 (-0.3, n=19) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.57 (+1.6, n=102) | 1.03 (+1.0, n=60) | 0.83 (-0.8, n=130) | 0.83 (-0.7, n=85) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=19) | 0.73 (-0.6, n=13) |
| Makarska | 1.16 (-1.1, n=102) | 1.18 (-1.1, n=60) | 3.66 (-3.7, n=130) | 1.82 (-1.8, n=85) |
| Hvar | 0.37 (+0.1, n=101) | 0.58 (-0.6, n=59) | 0.53 (-0.5, n=128) | 0.37 (-0.1, n=84) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.47 (+0.1, n=70) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 4%, false 88%, 0.22 mm (n=140) | caught 33%, false 75%, 0.26 mm (n=56) | caught 88%, false 80%, 0.56 mm (n=182) | caught 51%, false 71%, 0.29 mm (n=170) |
| 0-24 h | caught 4%, false 88%, 0.23 mm (n=136) | caught 33%, false 75%, 0.26 mm (n=56) | caught 94%, false 79%, 0.57 mm (n=162) | caught 56%, false 71%, 0.30 mm (n=160) |
| 25-48 h | caught –, false –, 0.00 mm (n=4) | – | caught 33%, false 93%, 0.47 mm (n=20) | caught 0%, false –, 0.19 mm (n=10) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 17%, false 26%, 1.80 mm (n=350) | caught 31%, false 20%, 1.86 mm (n=140) | caught 70%, false 31%, 1.27 mm (n=460) | caught 35%, false 30%, 1.64 mm (n=425) |
| 0-24 h | caught 18%, false 26%, 1.69 mm (n=340) | caught 31%, false 20%, 1.86 mm (n=140) | caught 72%, false 33%, 1.02 mm (n=410) | caught 38%, false 30%, 1.48 mm (n=400) |
| 25-48 h | caught 0%, false –, 5.42 mm (n=10) | – | caught 60%, false 13%, 3.28 mm (n=50) | caught 4%, false 0%, 4.24 mm (n=25) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.38 (-0.4, n=102) | 2.44 (-1.0, n=60) | 3.62 (-3.0, n=130) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
