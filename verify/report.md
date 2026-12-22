# Forecast check

Updated 2026-12-22T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.68 (-0.4, n=1984) | 1.06 (+0.2, n=1055) | 1.70 (-1.4, n=2243) | 1.34 (-0.9, n=1866) |
| 0-24 h | 1.42 (-0.3, n=1002) | 0.96 (+0.0, n=523) | 1.56 (-1.3, n=1062) | 1.18 (-0.9, n=962) |
| 25-48 h | 1.80 (-0.6, n=663) | 0.98 (+0.2, n=352) | 1.72 (-1.3, n=749) | 1.38 (-1.0, n=619) |
| 49-72 h | 2.21 (-0.2, n=319) | 1.50 (+0.8, n=180) | 2.04 (-1.5, n=432) | 1.83 (-0.7, n=285) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.53 (+1.5, n=551) | 1.29 (+1.3, n=294) | 0.85 (-0.7, n=623) | 1.02 (-0.4, n=519) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.69 (-2.7, n=551) | 1.12 (-0.3, n=294) | 3.47 (-3.5, n=623) | 1.93 (-1.9, n=519) |
| Hvar | 0.89 (-0.3, n=550) | 0.77 (-0.1, n=293) | 0.83 (-0.6, n=621) | 1.16 (-0.7, n=518) |
| Komiža | 1.49 (+0.7, n=266) | 1.08 (-0.2, n=138) | 1.33 (+0.6, n=301) | 1.21 (-0.2, n=250) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 25%, false 39%, 0.65 mm (n=605) | caught 60%, false 30%, 0.68 mm (n=276) | caught 90%, false 54%, 0.73 mm (n=714) | caught 53%, false 49%, 0.65 mm (n=666) |
| 0-24 h | caught 36%, false 33%, 0.73 mm (n=363) | caught 63%, false 25%, 0.56 mm (n=170) | caught 91%, false 54%, 0.75 mm (n=402) | caught 59%, false 44%, 0.65 mm (n=388) |
| 25-48 h | caught 7%, false 69%, 0.63 mm (n=178) | caught 59%, false 39%, 0.95 mm (n=80) | caught 92%, false 48%, 0.79 mm (n=220) | caught 50%, false 49%, 0.74 mm (n=199) |
| 49-72 h | caught 0%, false 100%, 0.29 mm (n=64) | caught 29%, false 50%, 0.58 mm (n=26) | caught 68%, false 74%, 0.50 mm (n=92) | caught 11%, false 91%, 0.48 mm (n=79) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.19 mm (n=2395) | caught 51%, false 32%, 1.14 mm (n=1110) | caught 87%, false 49%, 1.10 mm (n=2740) | caught 52%, false 39%, 1.12 mm (n=2595) |
| 0-24 h | caught 41%, false 29%, 1.38 mm (n=1275) | caught 51%, false 24%, 1.26 mm (n=610) | caught 86%, false 40%, 1.17 mm (n=1360) | caught 54%, false 30%, 1.24 mm (n=1340) |
| 25-48 h | caught 19%, false 57%, 1.15 mm (n=800) | caught 55%, false 39%, 1.05 mm (n=370) | caught 91%, false 51%, 1.18 mm (n=920) | caught 52%, false 45%, 1.19 mm (n=860) |
| 49-72 h | caught 11%, false 79%, 0.56 mm (n=320) | caught 27%, false 71%, 0.80 mm (n=130) | caught 87%, false 75%, 0.70 mm (n=460) | caught 29%, false 73%, 0.56 mm (n=395) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (+0.1, n=550) | 1.86 (+0.0, n=294) | 2.04 (-1.2, n=623) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
