# Forecast check

Updated 2026-12-21T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.00 (+0.2, n=512) | 0.94 (-0.3, n=291) | 1.57 (-1.5, n=663) | 0.95 (-0.7, n=436) |
| 0-24 h | 0.97 (+0.1, n=422) | 0.93 (-0.3, n=231) | 1.58 (-1.5, n=498) | 0.93 (-0.7, n=378) |
| 25-48 h | 1.14 (+0.2, n=90) | 0.96 (-0.2, n=60) | 1.54 (-1.4, n=165) | 1.02 (-0.8, n=58) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.58 (+1.6, n=147) | 1.13 (+1.1, n=84) | 0.76 (-0.7, n=189) | 0.77 (-0.6, n=126) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.81 (-2.8, n=22) | 0.73 (-0.6, n=13) |
| Makarska | 1.16 (-1.1, n=147) | 1.19 (-1.2, n=84) | 3.72 (-3.7, n=189) | 1.84 (-1.8, n=126) |
| Hvar | 0.39 (+0.1, n=146) | 0.53 (-0.5, n=83) | 0.49 (-0.4, n=187) | 0.40 (-0.2, n=125) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.50 (+0.2, n=76) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 17%, false 41%, 0.44 mm (n=216) | caught 57%, false 36%, 0.36 mm (n=90) | caught 95%, false 56%, 0.62 mm (n=286) | caught 46%, false 53%, 0.47 mm (n=252) |
| 0-24 h | caught 20%, false 39%, 0.42 mm (n=192) | caught 52%, false 38%, 0.34 mm (n=84) | caught 97%, false 60%, 0.63 mm (n=232) | caught 49%, false 54%, 0.44 mm (n=216) |
| 25-48 h | caught 0%, false 100%, 0.68 mm (n=24) | caught 100%, false 20%, 0.61 mm (n=6) | caught 91%, false 38%, 0.56 mm (n=54) | caught 35%, false 43%, 0.62 mm (n=36) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 12%, 1.84 mm (n=540) | caught 45%, false 9%, 1.83 mm (n=225) | caught 81%, false 19%, 1.41 mm (n=720) | caught 44%, false 17%, 1.66 mm (n=630) |
| 0-24 h | caught 28%, false 13%, 1.72 mm (n=480) | caught 42%, false 10%, 1.80 mm (n=210) | caught 80%, false 22%, 1.25 mm (n=585) | caught 44%, false 19%, 1.55 mm (n=540) |
| 25-48 h | caught 15%, false 0%, 2.83 mm (n=60) | caught 80%, false 0%, 2.12 mm (n=15) | caught 84%, false 5%, 2.14 mm (n=135) | caught 43%, false 0%, 2.34 mm (n=90) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.64 (+0.2, n=147) | 2.72 (-0.2, n=84) | 3.44 (-2.3, n=189) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
