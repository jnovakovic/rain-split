# Forecast check

Updated 2026-12-21T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.31 (-0.2, n=1006) | 0.92 (-0.1, n=556) | 1.52 (-1.2, n=1201) | 1.12 (-0.9, n=907) |
| 0-24 h | 1.14 (-0.1, n=658) | 0.91 (-0.1, n=351) | 1.50 (-1.3, n=718) | 1.03 (-0.9, n=618) |
| 25-48 h | 1.59 (-0.5, n=319) | 0.93 (+0.0, n=180) | 1.52 (-1.1, n=405) | 1.29 (-1.1, n=275) |
| 49-72 h | 2.19 (-0.6, n=29) | 1.05 (+0.3, n=25) | 1.74 (-1.1, n=78) | 1.44 (-0.8, n=14) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.41 (+1.4, n=279) | 1.27 (+1.3, n=155) | 0.69 (-0.5, n=333) | 0.71 (-0.6, n=252) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 2.16 (-2.1, n=279) | 0.95 (-0.8, n=155) | 3.51 (-3.5, n=333) | 2.08 (-2.1, n=252) |
| Hvar | 0.55 (-0.2, n=278) | 0.54 (-0.4, n=154) | 0.53 (-0.4, n=331) | 0.69 (-0.5, n=251) |
| Komiža | 0.96 (+0.6, n=137) | 0.97 (-0.6, n=73) | 0.92 (+0.6, n=165) | 0.94 (-0.0, n=124) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 24%, 0.67 mm (n=350) | caught 63%, false 28%, 0.68 mm (n=154) | caught 93%, false 47%, 0.85 mm (n=438) | caught 61%, false 38%, 0.67 mm (n=399) |
| 0-24 h | caught 37%, false 22%, 0.68 mm (n=267) | caught 62%, false 27%, 0.63 mm (n=122) | caught 94%, false 52%, 0.81 mm (n=306) | caught 60%, false 42%, 0.65 mm (n=292) |
| 25-48 h | caught 6%, false 50%, 0.66 mm (n=82) | caught 65%, false 32%, 0.84 mm (n=32) | caught 92%, false 35%, 0.97 mm (n=124) | caught 62%, false 31%, 0.75 mm (n=103) |
| 49-72 h | caught –, false –, 0.00 mm (n=1) | – | caught 100%, false 50%, 0.40 mm (n=8) | caught –, false –, 0.00 mm (n=4) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 18%, 1.60 mm (n=1120) | caught 58%, false 19%, 1.53 mm (n=500) | caught 87%, false 28%, 1.41 mm (n=1360) | caught 57%, false 22%, 1.49 mm (n=1260) |
| 0-24 h | caught 40%, false 15%, 1.61 mm (n=795) | caught 54%, false 16%, 1.64 mm (n=370) | caught 85%, false 25%, 1.36 mm (n=880) | caught 55%, false 21%, 1.47 mm (n=860) |
| 25-48 h | caught 25%, false 27%, 1.59 mm (n=320) | caught 74%, false 26%, 1.22 mm (n=130) | caught 91%, false 30%, 1.60 mm (n=440) | caught 61%, false 25%, 1.60 mm (n=380) |
| 49-72 h | caught 0%, false –, 0.86 mm (n=5) | – | caught 100%, false 70%, 0.54 mm (n=40) | caught 0%, false 100%, 0.37 mm (n=20) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.24 (-0.2, n=279) | 2.12 (-0.4, n=155) | 2.70 (-1.9, n=333) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
