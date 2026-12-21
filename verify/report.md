# Forecast check

Updated 2026-12-21T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.01 (+0.2, n=467) | 0.95 (-0.3, n=267) | 1.58 (-1.5, n=597) | 0.95 (-0.7, n=400) |
| 0-24 h | 0.97 (+0.1, n=395) | 0.94 (-0.3, n=219) | 1.59 (-1.5, n=456) | 0.94 (-0.7, n=354) |
| 25-48 h | 1.20 (+0.3, n=72) | 1.01 (-0.3, n=48) | 1.56 (-1.4, n=141) | 1.00 (-0.7, n=46) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.62 (+1.6, n=132) | 1.09 (+1.1, n=76) | 0.80 (-0.7, n=168) | 0.83 (-0.6, n=114) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=21) | 0.73 (-0.6, n=13) |
| Makarska | 1.18 (-1.2, n=132) | 1.24 (-1.2, n=76) | 3.74 (-3.7, n=168) | 1.84 (-1.8, n=114) |
| Hvar | 0.37 (+0.1, n=131) | 0.56 (-0.5, n=75) | 0.52 (-0.5, n=166) | 0.36 (-0.1, n=113) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.48 (+0.1, n=74) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 9%, false 61%, 0.34 mm (n=190) | caught 41%, false 52%, 0.33 mm (n=78) | caught 93%, false 63%, 0.61 mm (n=248) | caught 31%, false 68%, 0.41 mm (n=228) |
| 0-24 h | caught 10%, false 59%, 0.34 mm (n=174) | caught 41%, false 50%, 0.31 mm (n=76) | caught 95%, false 65%, 0.61 mm (n=206) | caught 38%, false 65%, 0.40 mm (n=200) |
| 25-48 h | caught 0%, false 100%, 0.38 mm (n=16) | caught –, false 100%, 0.71 mm (n=2) | caught 86%, false 50%, 0.61 mm (n=42) | caught 0%, false 100%, 0.49 mm (n=28) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 22%, false 16%, 1.75 mm (n=475) | caught 36%, false 12%, 1.79 mm (n=195) | caught 79%, false 22%, 1.35 mm (n=625) | caught 37%, false 21%, 1.62 mm (n=570) |
| 0-24 h | caught 23%, false 17%, 1.67 mm (n=435) | caught 36%, false 13%, 1.78 mm (n=190) | caught 78%, false 26%, 1.17 mm (n=520) | caught 39%, false 23%, 1.50 mm (n=500) |
| 25-48 h | caught 13%, false 0%, 2.69 mm (n=40) | caught 40%, false 0%, 2.22 mm (n=5) | caught 79%, false 6%, 2.26 mm (n=105) | caught 26%, false 0%, 2.43 mm (n=70) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.63 (+0.0, n=132) | 2.70 (-0.4, n=76) | 3.53 (-2.5, n=168) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
