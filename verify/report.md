# Forecast check

Updated 2026-12-22T12:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.54 (-0.2, n=1640) | 1.03 (+0.3, n=881) | 1.53 (-1.2, n=1889) | 1.17 (-0.6, n=1508) |
| 0-24 h | 1.30 (-0.2, n=890) | 0.94 (+0.1, n=465) | 1.47 (-1.2, n=955) | 1.06 (-0.7, n=846) |
| 25-48 h | 1.70 (-0.4, n=547) | 0.97 (+0.3, n=294) | 1.54 (-1.2, n=633) | 1.25 (-0.7, n=503) |
| 49-72 h | 2.15 (+0.3, n=203) | 1.54 (+1.2, n=122) | 1.72 (-1.2, n=301) | 1.48 (+0.5, n=159) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.57 (+1.5, n=456) | 1.35 (+1.3, n=246) | 0.76 (-0.6, n=526) | 0.91 (-0.1, n=420) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.55 (-2.5, n=63) | 0.69 (-0.6, n=48) |
| Makarska | 2.39 (-2.4, n=456) | 1.09 (-0.2, n=246) | 3.27 (-3.3, n=526) | 1.74 (-1.7, n=420) |
| Hvar | 0.82 (-0.2, n=455) | 0.72 (-0.0, n=245) | 0.68 (-0.4, n=524) | 0.95 (-0.3, n=419) |
| Komiža | 1.27 (+0.8, n=219) | 0.96 (-0.1, n=114) | 1.07 (+0.7, n=250) | 1.09 (+0.1, n=201) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.77 mm (n=511) | caught 63%, false 30%, 0.81 mm (n=229) | caught 92%, false 50%, 0.81 mm (n=617) | caught 56%, false 47%, 0.76 mm (n=567) |
| 0-24 h | caught 37%, false 33%, 0.80 mm (n=332) | caught 64%, false 25%, 0.62 mm (n=154) | caught 93%, false 52%, 0.79 mm (n=373) | caught 61%, false 44%, 0.70 mm (n=356) |
| 25-48 h | caught 7%, false 69%, 0.77 mm (n=146) | caught 63%, false 39%, 1.18 mm (n=64) | caught 94%, false 42%, 0.88 mm (n=188) | caught 52%, false 49%, 0.88 mm (n=167) |
| 49-72 h | caught 0%, false 100%, 0.55 mm (n=33) | caught 40%, false 50%, 1.36 mm (n=11) | caught 83%, false 61%, 0.66 mm (n=56) | caught 15%, false 80%, 0.75 mm (n=44) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 38%, 1.48 mm (n=1925) | caught 51%, false 30%, 1.43 mm (n=875) | caught 87%, false 41%, 1.28 mm (n=2255) | caught 52%, false 37%, 1.38 mm (n=2100) |
| 0-24 h | caught 41%, false 29%, 1.57 mm (n=1120) | caught 51%, false 24%, 1.45 mm (n=530) | caught 86%, false 35%, 1.28 mm (n=1215) | caught 54%, false 30%, 1.41 mm (n=1180) |
| 25-48 h | caught 19%, false 57%, 1.43 mm (n=640) | caught 55%, false 38%, 1.34 mm (n=290) | caught 91%, false 43%, 1.38 mm (n=760) | caught 52%, false 45%, 1.46 mm (n=700) |
| 49-72 h | caught 11%, false 75%, 1.03 mm (n=165) | caught 27%, false 62%, 1.66 mm (n=55) | caught 87%, false 63%, 0.98 mm (n=280) | caught 29%, false 57%, 0.95 mm (n=220) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.15 (+0.1, n=456) | 2.01 (-0.1, n=246) | 2.27 (-1.5, n=526) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
