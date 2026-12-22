# Forecast check

Updated 2026-12-22T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.47 (-0.2, n=1345) | 1.00 (+0.2, n=731) | 1.52 (-1.2, n=1582) | 1.11 (-0.7, n=1225) |
| 0-24 h | 1.25 (-0.1, n=790) | 0.92 (+0.0, n=415) | 1.47 (-1.2, n=860) | 1.03 (-0.7, n=746) |
| 25-48 h | 1.66 (-0.4, n=447) | 0.97 (+0.3, n=244) | 1.54 (-1.2, n=533) | 1.22 (-0.8, n=403) |
| 49-72 h | 2.23 (+0.1, n=108) | 1.60 (+1.3, n=72) | 1.73 (-1.3, n=189) | 1.38 (+0.3, n=76) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.61 (+1.6, n=385) | 1.36 (+1.4, n=210) | 0.78 (-0.6, n=451) | 0.84 (-0.1, n=352) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.54 (-2.5, n=51) | 0.79 (-0.8, n=37) |
| Makarska | 2.33 (-2.3, n=385) | 1.07 (-0.3, n=210) | 3.32 (-3.3, n=451) | 1.83 (-1.8, n=352) |
| Hvar | 0.62 (-0.1, n=384) | 0.64 (-0.1, n=209) | 0.56 (-0.4, n=449) | 0.77 (-0.4, n=351) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 1.00 (+0.8, n=180) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 26%, 0.72 mm (n=446) | caught 61%, false 25%, 0.82 mm (n=199) | caught 93%, false 45%, 0.84 mm (n=546) | caught 55%, false 41%, 0.72 mm (n=499) |
| 0-24 h | caught 38%, false 21%, 0.71 mm (n=308) | caught 64%, false 24%, 0.66 mm (n=142) | caught 93%, false 51%, 0.79 mm (n=349) | caught 60%, false 40%, 0.66 mm (n=332) |
| 25-48 h | caught 4%, false 62%, 0.72 mm (n=122) | caught 61%, false 29%, 1.17 mm (n=52) | caught 94%, false 36%, 0.94 mm (n=164) | caught 52%, false 42%, 0.82 mm (n=143) |
| 49-72 h | caught 0%, false 100%, 1.07 mm (n=16) | caught 25%, false 0%, 1.75 mm (n=5) | caught 87%, false 32%, 0.86 mm (n=33) | caught 10%, false 50%, 0.94 mm (n=24) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 25%, 1.59 mm (n=1600) | caught 52%, false 20%, 1.53 mm (n=725) | caught 87%, false 33%, 1.38 mm (n=1900) | caught 52%, false 28%, 1.48 mm (n=1760) |
| 0-24 h | caught 41%, false 20%, 1.59 mm (n=1000) | caught 52%, false 18%, 1.55 mm (n=470) | caught 85%, false 30%, 1.31 mm (n=1095) | caught 54%, false 23%, 1.45 mm (n=1060) |
| 25-48 h | caught 19%, false 43%, 1.56 mm (n=520) | caught 55%, false 25%, 1.38 mm (n=230) | caught 91%, false 34%, 1.52 mm (n=640) | caught 52%, false 36%, 1.57 mm (n=580) |
| 49-72 h | caught 10%, false 50%, 1.74 mm (n=80) | caught 25%, false 20%, 2.53 mm (n=25) | caught 85%, false 45%, 1.33 mm (n=165) | caught 23%, false 37%, 1.36 mm (n=120) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.09 (-0.1, n=385) | 2.00 (-0.1, n=210) | 2.37 (-1.6, n=451) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
