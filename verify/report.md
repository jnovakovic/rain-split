# Forecast check

Updated 2026-12-21T11:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.07 (+0.0, n=717) | 0.90 (-0.1, n=399) | 1.51 (-1.2, n=888) | 0.94 (-0.8, n=629) |
| 0-24 h | 0.98 (+0.0, n=530) | 0.90 (-0.2, n=285) | 1.54 (-1.4, n=599) | 0.92 (-0.8, n=486) |
| 25-48 h | 1.33 (-0.1, n=187) | 0.90 (+0.0, n=114) | 1.47 (-1.0, n=273) | 1.03 (-0.8, n=143) |
| 49-72 h | – | – | 1.18 (-0.1, n=16) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.47 (+1.5, n=200) | 1.21 (+1.2, n=112) | 0.69 (-0.6, n=248) | 0.69 (-0.5, n=176) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.62 (-2.6, n=30) | 0.70 (-0.6, n=20) |
| Makarska | 1.46 (-1.4, n=200) | 1.05 (-1.0, n=112) | 3.56 (-3.6, n=248) | 1.85 (-1.9, n=176) |
| Hvar | 0.46 (-0.0, n=199) | 0.51 (-0.4, n=111) | 0.49 (-0.3, n=246) | 0.44 (-0.2, n=175) |
| Komiža | 0.64 (+0.5, n=94) | 0.75 (-0.6, n=50) | 0.77 (+0.5, n=116) | 0.66 (-0.0, n=82) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 23%, 0.74 mm (n=280) | caught 72%, false 24%, 0.76 mm (n=120) | caught 97%, false 46%, 0.92 mm (n=362) | caught 61%, false 38%, 0.75 mm (n=323) |
| 0-24 h | caught 40%, false 23%, 0.73 mm (n=232) | caught 66%, false 27%, 0.68 mm (n=104) | caught 98%, false 52%, 0.85 mm (n=274) | caught 64%, false 41%, 0.69 mm (n=256) |
| 25-48 h | caught 3%, false 50%, 0.80 mm (n=48) | caught 100%, false 13%, 1.25 mm (n=16) | caught 95%, false 27%, 1.13 mm (n=88) | caught 56%, false 26%, 0.97 mm (n=67) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 9%, 2.14 mm (n=770) | caught 61%, false 9%, 2.11 mm (n=330) | caught 86%, false 16%, 1.72 mm (n=980) | caught 56%, false 13%, 1.96 mm (n=880) |
| 0-24 h | caught 41%, false 11%, 1.97 mm (n=620) | caught 56%, false 10%, 2.04 mm (n=280) | caught 84%, false 19%, 1.51 mm (n=720) | caught 56%, false 16%, 1.76 mm (n=680) |
| 25-48 h | caught 21%, false 0%, 2.87 mm (n=150) | caught 86%, false 7%, 2.53 mm (n=50) | caught 89%, false 9%, 2.28 mm (n=260) | caught 57%, false 5%, 2.64 mm (n=200) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.42 (-0.1, n=200) | 2.43 (-0.4, n=112) | 3.10 (-2.1, n=248) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
