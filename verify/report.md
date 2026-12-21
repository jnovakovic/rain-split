# Forecast check

Updated 2026-12-21T13:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.10 (-0.1, n=781) | 0.93 (-0.1, n=431) | 1.46 (-1.2, n=952) | 0.97 (-0.8, n=693) |
| 0-24 h | 1.00 (-0.0, n=562) | 0.92 (-0.2, n=301) | 1.50 (-1.3, n=623) | 0.94 (-0.8, n=518) |
| 25-48 h | 1.36 (-0.2, n=219) | 0.93 (-0.1, n=130) | 1.40 (-1.0, n=305) | 1.07 (-0.8, n=175) |
| 49-72 h | – | – | 1.14 (-0.4, n=24) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=216) | 1.23 (+1.2, n=120) | 0.67 (-0.5, n=264) | 0.73 (-0.6, n=192) |
| Sinj | 1.26 (-1.3, n=24) | 0.84 (-0.8, n=14) | 2.62 (-2.6, n=30) | 0.70 (-0.6, n=20) |
| Makarska | 1.55 (-1.5, n=216) | 1.03 (-0.9, n=120) | 3.44 (-3.4, n=264) | 1.80 (-1.8, n=192) |
| Hvar | 0.52 (-0.1, n=215) | 0.56 (-0.4, n=119) | 0.50 (-0.3, n=262) | 0.51 (-0.3, n=191) |
| Komiža | 0.66 (+0.3, n=110) | 0.86 (-0.8, n=58) | 0.72 (+0.4, n=132) | 0.78 (-0.2, n=98) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 23%, 0.72 mm (n=294) | caught 69%, false 26%, 0.74 mm (n=126) | caught 97%, false 46%, 0.90 mm (n=376) | caught 61%, false 39%, 0.73 mm (n=339) |
| 0-24 h | caught 40%, false 22%, 0.71 mm (n=240) | caught 63%, false 28%, 0.67 mm (n=108) | caught 98%, false 52%, 0.84 mm (n=280) | caught 63%, false 42%, 0.68 mm (n=264) |
| 25-48 h | caught 2%, false 50%, 0.73 mm (n=54) | caught 93%, false 19%, 1.18 mm (n=18) | caught 96%, false 29%, 1.06 mm (n=96) | caught 56%, false 29%, 0.89 mm (n=75) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 11%, 2.02 mm (n=840) | caught 60%, false 13%, 2.00 mm (n=360) | caught 86%, false 18%, 1.65 mm (n=1050) | caught 57%, false 15%, 1.85 mm (n=960) |
| 0-24 h | caught 41%, false 11%, 1.88 mm (n=660) | caught 55%, false 12%, 1.95 mm (n=300) | caught 84%, false 20%, 1.48 mm (n=750) | caught 56%, false 17%, 1.70 mm (n=720) |
| 25-48 h | caught 22%, false 6%, 2.53 mm (n=180) | caught 85%, false 15%, 2.26 mm (n=60) | caught 90%, false 13%, 2.07 mm (n=300) | caught 60%, false 9%, 2.31 mm (n=240) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.39 (-0.1, n=216) | 2.34 (-0.4, n=120) | 3.01 (-2.1, n=264) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
