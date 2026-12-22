# Forecast check

Updated 2026-12-22T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.64 (-0.4, n=1856) | 1.08 (+0.2, n=989) | 1.69 (-1.4, n=2122) | 1.31 (-0.8, n=1727) |
| 0-24 h | 1.39 (-0.3, n=962) | 0.98 (-0.0, n=501) | 1.55 (-1.3, n=1033) | 1.15 (-0.9, n=918) |
| 25-48 h | 1.78 (-0.6, n=619) | 1.02 (+0.2, n=330) | 1.70 (-1.4, n=705) | 1.35 (-0.9, n=575) |
| 49-72 h | 2.22 (-0.3, n=275) | 1.54 (+0.8, n=158) | 2.04 (-1.6, n=384) | 1.81 (-0.5, n=234) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.49 (+1.4, n=516) | 1.34 (+1.3, n=276) | 0.82 (-0.7, n=590) | 0.96 (-0.3, n=481) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.63 (-2.6, n=516) | 1.15 (-0.3, n=276) | 3.46 (-3.5, n=590) | 1.91 (-1.9, n=481) |
| Hvar | 0.92 (-0.3, n=515) | 0.77 (-0.1, n=275) | 0.86 (-0.6, n=588) | 1.10 (-0.6, n=480) |
| Komiža | 1.38 (+0.5, n=243) | 1.07 (-0.3, n=126) | 1.24 (+0.4, n=279) | 1.24 (-0.1, n=225) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.69 mm (n=570) | caught 63%, false 30%, 0.72 mm (n=258) | caught 92%, false 54%, 0.76 mm (n=681) | caught 56%, false 49%, 0.69 mm (n=628) |
| 0-24 h | caught 37%, false 33%, 0.75 mm (n=352) | caught 64%, false 25%, 0.58 mm (n=164) | caught 93%, false 54%, 0.76 mm (n=394) | caught 61%, false 44%, 0.67 mm (n=376) |
| 25-48 h | caught 7%, false 69%, 0.67 mm (n=166) | caught 63%, false 39%, 1.02 mm (n=74) | caught 94%, false 48%, 0.84 mm (n=208) | caught 52%, false 49%, 0.78 mm (n=187) |
| 49-72 h | caught 0%, false 100%, 0.35 mm (n=52) | caught 40%, false 50%, 0.75 mm (n=20) | caught 83%, false 74%, 0.57 mm (n=79) | caught 15%, false 90%, 0.58 mm (n=65) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.29 mm (n=2220) | caught 51%, false 32%, 1.24 mm (n=1020) | caught 87%, false 48%, 1.16 mm (n=2575) | caught 52%, false 39%, 1.21 mm (n=2405) |
| 0-24 h | caught 41%, false 29%, 1.45 mm (n=1220) | caught 51%, false 24%, 1.33 mm (n=580) | caught 86%, false 39%, 1.21 mm (n=1320) | caught 54%, false 30%, 1.30 mm (n=1280) |
| 25-48 h | caught 19%, false 57%, 1.24 mm (n=740) | caught 55%, false 39%, 1.14 mm (n=340) | caught 91%, false 49%, 1.26 mm (n=860) | caught 52%, false 45%, 1.28 mm (n=800) |
| 49-72 h | caught 11%, false 78%, 0.68 mm (n=260) | caught 27%, false 71%, 1.03 mm (n=100) | caught 87%, false 74%, 0.81 mm (n=395) | caught 29%, false 72%, 0.68 mm (n=325) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (+0.1, n=516) | 1.94 (+0.0, n=276) | 2.13 (-1.3, n=590) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
