# Forecast check

Updated 2026-12-22T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.65 (-0.4, n=1892) | 1.07 (+0.2, n=1007) | 1.69 (-1.4, n=2155) | 1.32 (-0.8, n=1766) |
| 0-24 h | 1.40 (-0.3, n=974) | 0.97 (-0.0, n=507) | 1.55 (-1.3, n=1042) | 1.16 (-0.9, n=930) |
| 25-48 h | 1.79 (-0.6, n=631) | 1.00 (+0.2, n=336) | 1.70 (-1.4, n=717) | 1.36 (-0.9, n=587) |
| 49-72 h | 2.21 (-0.3, n=287) | 1.52 (+0.8, n=164) | 2.03 (-1.6, n=396) | 1.84 (-0.6, n=249) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.51 (+1.5, n=528) | 1.33 (+1.3, n=282) | 0.82 (-0.7, n=601) | 0.98 (-0.3, n=494) |
| Sinj | 1.70 (-1.7, n=66) | 0.94 (-0.9, n=36) | 2.88 (-2.9, n=75) | 1.21 (-1.1, n=60) |
| Makarska | 2.65 (-2.6, n=528) | 1.14 (-0.3, n=282) | 3.46 (-3.5, n=601) | 1.92 (-1.9, n=494) |
| Hvar | 0.91 (-0.3, n=527) | 0.76 (-0.1, n=281) | 0.84 (-0.6, n=599) | 1.12 (-0.6, n=493) |
| Komiža | 1.38 (+0.5, n=243) | 1.07 (-0.3, n=126) | 1.24 (+0.4, n=279) | 1.24 (-0.1, n=225) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.68 mm (n=582) | caught 63%, false 30%, 0.71 mm (n=264) | caught 92%, false 54%, 0.75 mm (n=692) | caught 56%, false 49%, 0.68 mm (n=641) |
| 0-24 h | caught 37%, false 33%, 0.74 mm (n=356) | caught 64%, false 25%, 0.58 mm (n=166) | caught 93%, false 54%, 0.76 mm (n=397) | caught 61%, false 44%, 0.66 mm (n=380) |
| 25-48 h | caught 7%, false 69%, 0.66 mm (n=170) | caught 63%, false 39%, 1.00 mm (n=76) | caught 94%, false 49%, 0.82 mm (n=212) | caught 52%, false 49%, 0.77 mm (n=191) |
| 49-72 h | caught 0%, false 100%, 0.33 mm (n=56) | caught 40%, false 50%, 0.68 mm (n=22) | caught 83%, false 74%, 0.55 mm (n=83) | caught 15%, false 91%, 0.54 mm (n=70) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.25 mm (n=2280) | caught 51%, false 32%, 1.20 mm (n=1050) | caught 87%, false 48%, 1.14 mm (n=2630) | caught 52%, false 39%, 1.18 mm (n=2470) |
| 0-24 h | caught 41%, false 29%, 1.42 mm (n=1240) | caught 51%, false 24%, 1.30 mm (n=590) | caught 86%, false 39%, 1.19 mm (n=1335) | caught 54%, false 30%, 1.28 mm (n=1300) |
| 25-48 h | caught 19%, false 57%, 1.21 mm (n=760) | caught 55%, false 39%, 1.11 mm (n=350) | caught 91%, false 50%, 1.23 mm (n=880) | caught 52%, false 45%, 1.25 mm (n=820) |
| 49-72 h | caught 11%, false 78%, 0.64 mm (n=280) | caught 27%, false 71%, 0.94 mm (n=110) | caught 87%, false 74%, 0.77 mm (n=415) | caught 29%, false 72%, 0.64 mm (n=350) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (+0.1, n=528) | 1.91 (+0.0, n=282) | 2.09 (-1.3, n=601) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
