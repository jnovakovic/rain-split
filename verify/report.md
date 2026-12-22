# Forecast check

Updated 2026-12-22T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.35 (-0.3, n=1180) | 0.94 (+0.1, n=641) | 1.52 (-1.2, n=1396) | 1.07 (-0.8, n=1069) |
| 0-24 h | 1.18 (-0.1, n=730) | 0.91 (-0.1, n=385) | 1.48 (-1.3, n=794) | 1.01 (-0.8, n=686) |
| 25-48 h | 1.56 (-0.5, n=387) | 0.90 (+0.1, n=214) | 1.53 (-1.2, n=473) | 1.21 (-1.0, n=343) |
| 49-72 h | 1.99 (-0.3, n=63) | 1.35 (+0.8, n=42) | 1.76 (-1.3, n=129) | 1.09 (-0.2, n=40) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.40 (+1.4, n=330) | 1.25 (+1.3, n=180) | 0.78 (-0.7, n=390) | 0.70 (-0.5, n=300) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.56 (-2.6, n=50) | 0.79 (-0.8, n=37) |
| Makarska | 2.22 (-2.2, n=330) | 1.02 (-0.5, n=180) | 3.36 (-3.4, n=390) | 1.92 (-1.9, n=300) |
| Hvar | 0.55 (-0.2, n=329) | 0.55 (-0.2, n=179) | 0.53 (-0.4, n=388) | 0.70 (-0.5, n=299) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 0.99 (+0.7, n=178) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 27%, 0.60 mm (n=396) | caught 63%, false 29%, 0.60 mm (n=174) | caught 93%, false 48%, 0.78 mm (n=490) | caught 61%, false 42%, 0.61 mm (n=447) |
| 0-24 h | caught 37%, false 22%, 0.63 mm (n=288) | caught 62%, false 27%, 0.58 mm (n=132) | caught 94%, false 52%, 0.77 mm (n=328) | caught 60%, false 42%, 0.61 mm (n=312) |
| 25-48 h | caught 6%, false 62%, 0.54 mm (n=102) | caught 65%, false 35%, 0.65 mm (n=42) | caught 92%, false 39%, 0.87 mm (n=144) | caught 62%, false 41%, 0.68 mm (n=123) |
| 49-72 h | caught –, false 100%, 0.04 mm (n=6) | – | caught 100%, false 50%, 0.18 mm (n=18) | caught –, false 100%, 0.01 mm (n=12) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 35%, false 23%, 1.41 mm (n=1350) | caught 57%, false 20%, 1.33 mm (n=600) | caught 86%, false 32%, 1.24 mm (n=1620) | caught 55%, false 27%, 1.32 mm (n=1500) |
| 0-24 h | caught 39%, false 17%, 1.48 mm (n=900) | caught 53%, false 17%, 1.48 mm (n=420) | caught 85%, false 28%, 1.25 mm (n=990) | caught 55%, false 22%, 1.35 mm (n=960) |
| 25-48 h | caught 24%, false 40%, 1.33 mm (n=420) | caught 68%, false 26%, 0.97 mm (n=180) | caught 89%, false 35%, 1.37 mm (n=540) | caught 59%, false 35%, 1.38 mm (n=480) |
| 49-72 h | caught 0%, false 100%, 0.44 mm (n=30) | – | caught 65%, false 67%, 0.41 mm (n=90) | caught 8%, false 75%, 0.30 mm (n=60) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.2, n=330) | 2.06 (-0.3, n=180) | 2.49 (-1.8, n=390) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
