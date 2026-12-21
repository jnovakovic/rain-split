# Forecast check

Updated 2026-12-21T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.01 (+0.1, n=589) | 0.90 (-0.2, n=335) | 1.57 (-1.4, n=740) | 0.95 (-0.8, n=513) |
| 0-24 h | 0.96 (+0.1, n=466) | 0.91 (-0.3, n=253) | 1.58 (-1.5, n=531) | 0.93 (-0.8, n=422) |
| 25-48 h | 1.18 (+0.0, n=123) | 0.89 (-0.1, n=82) | 1.55 (-1.3, n=209) | 1.07 (-0.8, n=91) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.47 (+1.5, n=168) | 1.13 (+1.1, n=96) | 0.73 (-0.7, n=210) | 0.73 (-0.6, n=147) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.64 (-2.6, n=29) | 0.70 (-0.6, n=20) |
| Makarska | 1.23 (-1.2, n=168) | 1.14 (-1.1, n=96) | 3.71 (-3.7, n=210) | 1.87 (-1.9, n=147) |
| Hvar | 0.43 (+0.0, n=167) | 0.49 (-0.4, n=95) | 0.48 (-0.4, n=208) | 0.45 (-0.3, n=146) |
| Komiža | 0.63 (+0.5, n=62) | 0.79 (-0.7, n=34) | 0.64 (+0.3, n=83) | 0.53 (+0.2, n=53) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 24%, 0.71 mm (n=252) | caught 69%, false 25%, 0.73 mm (n=108) | caught 96%, false 49%, 0.86 mm (n=322) | caught 61%, false 38%, 0.71 mm (n=294) |
| 0-24 h | caught 33%, false 23%, 0.72 mm (n=216) | caught 63%, false 28%, 0.66 mm (n=96) | caught 97%, false 55%, 0.78 mm (n=250) | caught 60%, false 43%, 0.66 mm (n=240) |
| 25-48 h | caught 4%, false 50%, 0.67 mm (n=36) | caught 100%, false 9%, 1.30 mm (n=12) | caught 94%, false 27%, 1.14 mm (n=72) | caught 63%, false 19%, 0.91 mm (n=54) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 32%, false 8%, 2.19 mm (n=630) | caught 55%, false 6%, 2.12 mm (n=270) | caught 84%, false 16%, 1.65 mm (n=810) | caught 52%, false 12%, 1.98 mm (n=735) |
| 0-24 h | caught 34%, false 9%, 2.00 mm (n=540) | caught 50%, false 7%, 2.03 mm (n=240) | caught 82%, false 20%, 1.41 mm (n=630) | caught 51%, false 15%, 1.76 mm (n=600) |
| 25-48 h | caught 18%, false 0%, 3.33 mm (n=90) | caught 87%, false 0%, 2.83 mm (n=30) | caught 88%, false 3%, 2.50 mm (n=180) | caught 56%, false 0%, 2.93 mm (n=135) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.60 (-0.1, n=168) | 2.55 (-0.4, n=96) | 3.41 (-2.3, n=210) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
