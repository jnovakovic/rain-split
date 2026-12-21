# Forecast check

Updated 2026-12-21T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.22 (-0.2, n=907) | 0.95 (-0.1, n=501) | 1.46 (-1.2, n=1102) | 1.06 (-0.9, n=808) |
| 0-24 h | 1.08 (-0.1, n=618) | 0.93 (-0.2, n=329) | 1.48 (-1.3, n=689) | 0.99 (-0.9, n=574) |
| 25-48 h | 1.50 (-0.4, n=275) | 0.96 (-0.0, n=158) | 1.45 (-1.1, n=361) | 1.21 (-1.0, n=231) |
| 49-72 h | 2.12 (-1.2, n=14) | 1.13 (-0.1, n=14) | 1.44 (-1.1, n=52) | 1.23 (-1.2, n=3) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=252) | 1.30 (+1.3, n=140) | 0.64 (-0.5, n=306) | 0.72 (-0.6, n=225) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 1.93 (-1.9, n=252) | 1.03 (-0.9, n=140) | 3.48 (-3.5, n=306) | 1.99 (-2.0, n=225) |
| Hvar | 0.54 (-0.2, n=251) | 0.54 (-0.4, n=139) | 0.51 (-0.3, n=304) | 0.60 (-0.4, n=224) |
| Komiža | 0.66 (+0.2, n=119) | 0.94 (-0.8, n=63) | 0.69 (+0.4, n=147) | 0.83 (-0.3, n=106) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 22%, 0.71 mm (n=326) | caught 63%, false 26%, 0.73 mm (n=142) | caught 93%, false 45%, 0.88 mm (n=414) | caught 61%, false 37%, 0.71 mm (n=372) |
| 0-24 h | caught 37%, false 22%, 0.71 mm (n=256) | caught 62%, false 27%, 0.66 mm (n=116) | caught 94%, false 51%, 0.83 mm (n=298) | caught 60%, false 41%, 0.67 mm (n=280) |
| 25-48 h | caught 6%, false 25%, 0.71 mm (n=70) | caught 65%, false 24%, 1.02 mm (n=26) | caught 92%, false 29%, 1.02 mm (n=112) | caught 62%, false 25%, 0.83 mm (n=91) |
| 49-72 h | – | – | caught 100%, false 25%, 0.56 mm (n=4) | caught –, false –, 0.00 mm (n=1) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 38%, false 14%, 1.73 mm (n=1000) | caught 59%, false 18%, 1.68 mm (n=440) | caught 87%, false 24%, 1.49 mm (n=1240) | caught 58%, false 20%, 1.61 mm (n=1125) |
| 0-24 h | caught 41%, false 14%, 1.70 mm (n=740) | caught 55%, false 16%, 1.74 mm (n=340) | caught 85%, false 23%, 1.40 mm (n=840) | caught 56%, false 19%, 1.55 mm (n=800) |
| 25-48 h | caught 27%, false 16%, 1.82 mm (n=260) | caught 77%, false 25%, 1.46 mm (n=100) | caught 90%, false 24%, 1.76 mm (n=380) | caught 63%, false 21%, 1.80 mm (n=320) |
| 49-72 h | – | – | caught 100%, false 75%, 0.51 mm (n=20) | caught –, false 100%, 0.10 mm (n=5) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.31 (-0.2, n=252) | 2.22 (-0.4, n=140) | 2.89 (-2.1, n=306) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
