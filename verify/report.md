# Forecast check

Updated 2026-12-21T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.33 (-0.3, n=1090) | 0.92 (-0.0, n=596) | 1.54 (-1.2, n=1306) | 1.10 (-0.9, n=979) |
| 0-24 h | 1.16 (-0.1, n=694) | 0.90 (-0.1, n=367) | 1.50 (-1.3, n=767) | 1.02 (-0.8, n=650) |
| 25-48 h | 1.57 (-0.5, n=351) | 0.91 (+0.1, n=196) | 1.53 (-1.1, n=437) | 1.26 (-1.0, n=307) |
| 49-72 h | 2.00 (-0.5, n=45) | 1.12 (+0.5, n=33) | 1.80 (-1.2, n=102) | 1.18 (-0.5, n=22) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.37 (+1.3, n=300) | 1.23 (+1.2, n=165) | 0.74 (-0.6, n=360) | 0.69 (-0.6, n=270) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.56 (-2.6, n=50) | 0.79 (-0.8, n=37) |
| Makarska | 2.18 (-2.2, n=300) | 0.99 (-0.7, n=165) | 3.44 (-3.4, n=360) | 2.01 (-2.0, n=270) |
| Hvar | 0.56 (-0.3, n=299) | 0.54 (-0.3, n=164) | 0.54 (-0.4, n=358) | 0.71 (-0.6, n=269) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 0.99 (+0.7, n=178) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 25%, 0.64 mm (n=369) | caught 63%, false 28%, 0.64 mm (n=162) | caught 93%, false 47%, 0.82 mm (n=463) | caught 61%, false 40%, 0.65 mm (n=417) |
| 0-24 h | caught 37%, false 22%, 0.66 mm (n=276) | caught 62%, false 27%, 0.61 mm (n=126) | caught 94%, false 51%, 0.79 mm (n=319) | caught 60%, false 42%, 0.63 mm (n=300) |
| 25-48 h | caught 6%, false 57%, 0.61 mm (n=90) | caught 65%, false 32%, 0.75 mm (n=36) | caught 92%, false 38%, 0.93 mm (n=132) | caught 62%, false 36%, 0.73 mm (n=111) |
| 49-72 h | caught –, false –, 0.00 mm (n=3) | – | caught 100%, false 50%, 0.27 mm (n=12) | caught –, false –, 0.00 mm (n=6) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 19%, 1.53 mm (n=1215) | caught 58%, false 19%, 1.46 mm (n=540) | caught 87%, false 30%, 1.33 mm (n=1485) | caught 57%, false 24%, 1.44 mm (n=1350) |
| 0-24 h | caught 40%, false 16%, 1.56 mm (n=840) | caught 54%, false 17%, 1.58 mm (n=390) | caught 85%, false 27%, 1.29 mm (n=945) | caught 55%, false 21%, 1.43 mm (n=900) |
| 25-48 h | caught 25%, false 34%, 1.50 mm (n=360) | caught 74%, false 25%, 1.13 mm (n=150) | caught 91%, false 33%, 1.52 mm (n=480) | caught 61%, false 30%, 1.52 mm (n=420) |
| 49-72 h | caught 0%, false –, 0.70 mm (n=15) | – | caught 100%, false 64%, 0.53 mm (n=60) | caught 20%, false 67%, 0.45 mm (n=30) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.19 (-0.2, n=300) | 2.09 (-0.4, n=165) | 2.60 (-1.8, n=360) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
