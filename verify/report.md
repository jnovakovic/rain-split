# Forecast check

Updated 2026-12-22T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.43 (-0.2, n=1312) | 0.98 (+0.2, n=713) | 1.52 (-1.2, n=1549) | 1.09 (-0.8, n=1192) |
| 0-24 h | 1.23 (-0.1, n=778) | 0.91 (+0.0, n=409) | 1.47 (-1.2, n=851) | 1.02 (-0.8, n=734) |
| 25-48 h | 1.62 (-0.5, n=435) | 0.95 (+0.2, n=238) | 1.54 (-1.2, n=521) | 1.21 (-0.9, n=391) |
| 49-72 h | 2.13 (-0.1, n=99) | 1.53 (+1.2, n=66) | 1.72 (-1.3, n=177) | 1.23 (+0.1, n=67) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.55 (+1.5, n=374) | 1.34 (+1.3, n=204) | 0.79 (-0.7, n=440) | 0.79 (-0.2, n=341) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.54 (-2.5, n=51) | 0.79 (-0.8, n=37) |
| Makarska | 2.31 (-2.3, n=374) | 1.05 (-0.3, n=204) | 3.31 (-3.3, n=440) | 1.84 (-1.8, n=341) |
| Hvar | 0.58 (-0.2, n=373) | 0.60 (-0.1, n=203) | 0.55 (-0.4, n=438) | 0.74 (-0.5, n=340) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 1.00 (+0.8, n=180) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 26%, 0.66 mm (n=436) | caught 60%, false 27%, 0.78 mm (n=194) | caught 93%, false 46%, 0.80 mm (n=536) | caught 56%, false 42%, 0.66 mm (n=488) |
| 0-24 h | caught 38%, false 21%, 0.67 mm (n=304) | caught 62%, false 25%, 0.65 mm (n=140) | caught 93%, false 51%, 0.77 mm (n=346) | caught 59%, false 41%, 0.63 mm (n=328) |
| 25-48 h | caught 5%, false 62%, 0.63 mm (n=118) | caught 58%, false 32%, 1.09 mm (n=50) | caught 93%, false 38%, 0.89 mm (n=160) | caught 54%, false 42%, 0.75 mm (n=139) |
| 49-72 h | caught 0%, false 100%, 0.72 mm (n=14) | caught 33%, false 0%, 1.33 mm (n=4) | caught 92%, false 35%, 0.62 mm (n=30) | caught 0%, false 100%, 0.62 mm (n=21) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 25%, 1.57 mm (n=1550) | caught 51%, false 19%, 1.50 mm (n=700) | caught 87%, false 32%, 1.37 mm (n=1850) | caught 52%, false 28%, 1.47 mm (n=1705) |
| 0-24 h | caught 40%, false 19%, 1.58 mm (n=980) | caught 51%, false 17%, 1.54 mm (n=460) | caught 85%, false 30%, 1.30 mm (n=1080) | caught 54%, false 23%, 1.44 mm (n=1040) |
| 25-48 h | caught 19%, false 43%, 1.55 mm (n=500) | caught 53%, false 25%, 1.31 mm (n=220) | caught 90%, false 34%, 1.51 mm (n=620) | caught 52%, false 36%, 1.56 mm (n=560) |
| 49-72 h | caught 3%, false 80%, 1.72 mm (n=70) | caught 23%, false 25%, 2.78 mm (n=20) | caught 85%, false 46%, 1.26 mm (n=150) | caught 14%, false 50%, 1.30 mm (n=105) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.09 (-0.0, n=374) | 2.03 (-0.1, n=204) | 2.36 (-1.5, n=440) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
