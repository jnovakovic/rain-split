# Forecast check

Updated 2026-12-22T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.62 (-0.4, n=1784) | 1.08 (+0.2, n=953) | 1.67 (-1.3, n=2053) | 1.28 (-0.8, n=1652) |
| 0-24 h | 1.37 (-0.3, n=938) | 0.98 (-0.0, n=489) | 1.54 (-1.3, n=1015) | 1.14 (-0.8, n=894) |
| 25-48 h | 1.77 (-0.6, n=595) | 1.02 (+0.2, n=318) | 1.68 (-1.3, n=681) | 1.33 (-0.9, n=551) |
| 49-72 h | 2.21 (-0.2, n=251) | 1.58 (+0.8, n=146) | 2.01 (-1.6, n=357) | 1.74 (-0.2, n=207) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.49 (+1.4, n=492) | 1.34 (+1.3, n=264) | 0.81 (-0.7, n=567) | 0.94 (-0.2, n=456) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.56 (-2.6, n=492) | 1.17 (-0.3, n=264) | 3.42 (-3.4, n=567) | 1.87 (-1.8, n=456) |
| Hvar | 0.91 (-0.3, n=491) | 0.76 (-0.1, n=263) | 0.82 (-0.6, n=565) | 1.04 (-0.5, n=455) |
| Komiža | 1.38 (+0.5, n=243) | 1.07 (-0.3, n=126) | 1.24 (+0.4, n=279) | 1.24 (-0.1, n=225) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.72 mm (n=546) | caught 63%, false 30%, 0.76 mm (n=246) | caught 92%, false 53%, 0.78 mm (n=658) | caught 56%, false 48%, 0.72 mm (n=603) |
| 0-24 h | caught 37%, false 33%, 0.77 mm (n=344) | caught 64%, false 25%, 0.60 mm (n=160) | caught 93%, false 54%, 0.77 mm (n=388) | caught 61%, false 44%, 0.68 mm (n=368) |
| 25-48 h | caught 7%, false 69%, 0.71 mm (n=158) | caught 63%, false 39%, 1.08 mm (n=70) | caught 94%, false 46%, 0.86 mm (n=200) | caught 52%, false 49%, 0.82 mm (n=179) |
| 49-72 h | caught 0%, false 100%, 0.41 mm (n=44) | caught 40%, false 50%, 0.93 mm (n=16) | caught 83%, false 71%, 0.62 mm (n=70) | caught 15%, false 89%, 0.66 mm (n=56) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 38%, 1.36 mm (n=2100) | caught 51%, false 31%, 1.31 mm (n=960) | caught 87%, false 46%, 1.20 mm (n=2460) | caught 52%, false 38%, 1.27 mm (n=2280) |
| 0-24 h | caught 41%, false 29%, 1.49 mm (n=1180) | caught 51%, false 24%, 1.37 mm (n=560) | caught 86%, false 38%, 1.23 mm (n=1290) | caught 54%, false 30%, 1.34 mm (n=1240) |
| 25-48 h | caught 19%, false 57%, 1.31 mm (n=700) | caught 55%, false 38%, 1.21 mm (n=320) | caught 91%, false 47%, 1.31 mm (n=820) | caught 52%, false 45%, 1.35 mm (n=760) |
| 49-72 h | caught 11%, false 77%, 0.78 mm (n=220) | caught 27%, false 70%, 1.29 mm (n=80) | caught 87%, false 71%, 0.88 mm (n=350) | caught 29%, false 69%, 0.78 mm (n=280) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (+0.2, n=492) | 1.98 (+0.0, n=264) | 2.18 (-1.4, n=567) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
