# Forecast check

Updated 2026-12-21T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.00 (+0.1, n=533) | 0.93 (-0.3, n=303) | 1.56 (-1.5, n=684) | 0.95 (-0.8, n=457) |
| 0-24 h | 0.97 (+0.1, n=434) | 0.93 (-0.3, n=237) | 1.57 (-1.5, n=507) | 0.93 (-0.7, n=390) |
| 25-48 h | 1.12 (+0.2, n=99) | 0.95 (-0.1, n=66) | 1.53 (-1.4, n=177) | 1.04 (-0.8, n=67) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.55 (+1.5, n=154) | 1.14 (+1.1, n=88) | 0.75 (-0.7, n=196) | 0.75 (-0.6, n=133) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.81 (-2.8, n=22) | 0.73 (-0.6, n=13) |
| Makarska | 1.15 (-1.1, n=154) | 1.16 (-1.1, n=88) | 3.72 (-3.7, n=196) | 1.84 (-1.8, n=133) |
| Hvar | 0.41 (+0.1, n=153) | 0.52 (-0.5, n=87) | 0.48 (-0.4, n=194) | 0.44 (-0.2, n=132) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.50 (+0.2, n=76) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 21%, false 34%, 0.52 mm (n=228) | caught 62%, false 31%, 0.46 mm (n=96) | caught 95%, false 53%, 0.70 mm (n=298) | caught 52%, false 47%, 0.55 mm (n=266) |
| 0-24 h | caught 25%, false 32%, 0.50 mm (n=200) | caught 57%, false 34%, 0.44 mm (n=88) | caught 97%, false 58%, 0.68 mm (n=238) | caught 53%, false 50%, 0.50 mm (n=224) |
| 25-48 h | caught 0%, false 100%, 0.70 mm (n=28) | caught 100%, false 14%, 0.60 mm (n=8) | caught 92%, false 33%, 0.77 mm (n=60) | caught 48%, false 30%, 0.77 mm (n=42) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 10%, 1.92 mm (n=570) | caught 49%, false 7%, 1.83 mm (n=240) | caught 82%, false 18%, 1.44 mm (n=750) | caught 47%, false 15%, 1.70 mm (n=665) |
| 0-24 h | caught 30%, false 11%, 1.78 mm (n=500) | caught 45%, false 9%, 1.82 mm (n=220) | caught 81%, false 21%, 1.27 mm (n=600) | caught 47%, false 18%, 1.58 mm (n=560) |
| 25-48 h | caught 16%, false 0%, 2.89 mm (n=70) | caught 85%, false 0%, 1.98 mm (n=20) | caught 86%, false 4%, 2.14 mm (n=150) | caught 50%, false 0%, 2.34 mm (n=105) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.59 (+0.2, n=154) | 2.65 (-0.3, n=88) | 3.41 (-2.3, n=196) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
