# Forecast check

Updated 2026-12-21T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.01 (+0.2, n=449) | 0.96 (-0.3, n=255) | 1.56 (-1.5, n=579) | 0.92 (-0.7, n=382) |
| 0-24 h | 0.98 (+0.2, n=386) | 0.95 (-0.3, n=213) | 1.58 (-1.5, n=450) | 0.92 (-0.7, n=342) |
| 25-48 h | 1.23 (+0.4, n=63) | 1.03 (-0.2, n=42) | 1.50 (-1.3, n=129) | 0.89 (-0.5, n=40) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.67 (+1.7, n=126) | 1.13 (+1.1, n=72) | 0.76 (-0.7, n=162) | 0.78 (-0.6, n=108) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=21) | 0.73 (-0.6, n=13) |
| Makarska | 1.16 (-1.1, n=126) | 1.22 (-1.2, n=72) | 3.72 (-3.7, n=162) | 1.81 (-1.8, n=108) |
| Hvar | 0.37 (+0.1, n=125) | 0.58 (-0.6, n=71) | 0.53 (-0.5, n=160) | 0.36 (-0.1, n=107) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.48 (+0.1, n=74) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 9%, false 50%, 0.33 mm (n=180) | caught 41%, false 41%, 0.31 mm (n=72) | caught 93%, false 61%, 0.56 mm (n=238) | caught 31%, false 63%, 0.38 mm (n=216) |
| 0-24 h | caught 10%, false 46%, 0.32 mm (n=168) | caught 41%, false 41%, 0.31 mm (n=72) | caught 95%, false 65%, 0.58 mm (n=202) | caught 38%, false 62%, 0.37 mm (n=192) |
| 25-48 h | caught 0%, false 100%, 0.51 mm (n=12) | – | caught 86%, false 40%, 0.48 mm (n=36) | caught 0%, false 100%, 0.44 mm (n=24) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 20%, false 18%, 1.75 mm (n=450) | caught 31%, false 15%, 1.79 mm (n=180) | caught 78%, false 23%, 1.37 mm (n=600) | caught 34%, false 24%, 1.62 mm (n=540) |
| 0-24 h | caught 20%, false 19%, 1.66 mm (n=420) | caught 31%, false 15%, 1.79 mm (n=180) | caught 78%, false 26%, 1.17 mm (n=510) | caught 37%, false 25%, 1.50 mm (n=480) |
| 25-48 h | caught 10%, false 0%, 2.92 mm (n=30) | – | caught 75%, false 8%, 2.46 mm (n=90) | caught 16%, false 0%, 2.59 mm (n=60) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.59 (-0.1, n=126) | 2.70 (-0.6, n=72) | 3.62 (-2.7, n=162) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
