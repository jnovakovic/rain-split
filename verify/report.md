# Forecast check

Updated 2026-12-20T20:03Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.98 (+0.1, n=343) | 0.94 (-0.4, n=204) | 1.55 (-1.5, n=452) | 0.95 (-0.8, n=288) |
| 0-24 h | 0.96 (+0.1, n=314) | 0.93 (-0.4, n=179) | 1.59 (-1.5, n=374) | 0.96 (-0.8, n=274) |
| 25-48 h | 1.17 (+0.3, n=29) | 0.98 (-0.3, n=25) | 1.39 (-1.2, n=78) | 0.81 (-0.5, n=14) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.55 (+1.6, n=95) | 0.98 (+1.0, n=57) | 0.86 (-0.8, n=125) | 0.87 (-0.8, n=80) |
| Sinj | 1.55 (-1.5, n=11) | 1.14 (-1.1, n=7) | 2.99 (-3.0, n=14) | 1.15 (-1.1, n=8) |
| Makarska | 1.21 (-1.2, n=95) | 1.20 (-1.1, n=57) | 3.67 (-3.7, n=125) | 1.86 (-1.9, n=80) |
| Hvar | 0.35 (+0.1, n=94) | 0.60 (-0.6, n=56) | 0.55 (-0.5, n=123) | 0.36 (-0.1, n=79) |
| Komiža | 0.49 (+0.4, n=48) | 0.94 (-0.9, n=27) | 0.41 (+0.0, n=65) | 0.43 (+0.2, n=41) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 4%, false 67%, 0.20 mm (n=128) | caught 33%, false 69%, 0.23 mm (n=52) | caught 88%, false 79%, 0.54 mm (n=174) | caught 51%, false 70%, 0.29 mm (n=160) |
| 0-24 h | caught 4%, false 67%, 0.20 mm (n=126) | caught 33%, false 69%, 0.23 mm (n=52) | caught 94%, false 78%, 0.54 mm (n=158) | caught 56%, false 70%, 0.30 mm (n=152) |
| 25-48 h | caught –, false –, 0.00 mm (n=2) | – | caught 33%, false 90%, 0.50 mm (n=16) | caught 0%, false –, 0.24 mm (n=8) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 14%, false 33%, 1.57 mm (n=320) | caught 27%, false 24%, 1.70 mm (n=130) | caught 68%, false 33%, 1.15 mm (n=440) | caught 35%, false 32%, 1.47 mm (n=400) |
| 0-24 h | caught 14%, false 33%, 1.50 mm (n=315) | caught 27%, false 24%, 1.70 mm (n=130) | caught 71%, false 34%, 0.96 mm (n=400) | caught 37%, false 32%, 1.33 mm (n=380) |
| 25-48 h | caught 0%, false –, 6.04 mm (n=5) | – | caught 52%, false 19%, 3.01 mm (n=40) | caught 5%, false 0%, 4.10 mm (n=20) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.44 (-0.4, n=95) | 2.52 (-1.0, n=57) | 3.66 (-3.0, n=125) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
