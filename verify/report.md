# Forecast check

Updated 2026-12-21T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.99 (+0.1, n=554) | 0.92 (-0.2, n=315) | 1.56 (-1.5, n=705) | 0.95 (-0.8, n=478) |
| 0-24 h | 0.96 (+0.1, n=446) | 0.92 (-0.3, n=243) | 1.57 (-1.5, n=516) | 0.93 (-0.7, n=402) |
| 25-48 h | 1.11 (+0.1, n=108) | 0.93 (-0.1, n=72) | 1.53 (-1.4, n=189) | 1.05 (-0.8, n=76) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.51 (+1.5, n=161) | 1.14 (+1.1, n=92) | 0.74 (-0.7, n=203) | 0.72 (-0.5, n=140) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.81 (-2.8, n=22) | 0.73 (-0.6, n=13) |
| Makarska | 1.15 (-1.1, n=161) | 1.14 (-1.1, n=92) | 3.71 (-3.7, n=203) | 1.85 (-1.8, n=140) |
| Hvar | 0.43 (+0.0, n=160) | 0.50 (-0.5, n=91) | 0.48 (-0.4, n=201) | 0.44 (-0.2, n=139) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.50 (+0.2, n=76) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 24%, false 29%, 0.64 mm (n=240) | caught 66%, false 27%, 0.65 mm (n=102) | caught 96%, false 51%, 0.78 mm (n=310) | caught 57%, false 42%, 0.66 mm (n=280) |
| 0-24 h | caught 30%, false 27%, 0.63 mm (n=208) | caught 60%, false 31%, 0.59 mm (n=92) | caught 97%, false 57%, 0.73 mm (n=244) | caught 57%, false 46%, 0.60 mm (n=232) |
| 25-48 h | caught 0%, false 100%, 0.70 mm (n=32) | caught 100%, false 11%, 1.18 mm (n=10) | caught 93%, false 30%, 0.96 mm (n=66) | caught 57%, false 23%, 0.94 mm (n=48) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 9%, 1.98 mm (n=600) | caught 53%, false 7%, 1.90 mm (n=255) | caught 83%, false 17%, 1.51 mm (n=780) | caught 50%, false 13%, 1.77 mm (n=700) |
| 0-24 h | caught 33%, false 10%, 1.85 mm (n=520) | caught 48%, false 8%, 1.87 mm (n=230) | caught 81%, false 21%, 1.32 mm (n=615) | caught 49%, false 16%, 1.63 mm (n=580) |
| 25-48 h | caught 16%, false 0%, 2.84 mm (n=80) | caught 88%, false 0%, 2.21 mm (n=25) | caught 87%, false 4%, 2.24 mm (n=165) | caught 55%, false 0%, 2.43 mm (n=120) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.60 (+0.0, n=161) | 2.58 (-0.3, n=92) | 3.42 (-2.3, n=203) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
