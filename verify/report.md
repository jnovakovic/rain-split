# Forecast check

Updated 2027-01-01T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11915) | 1.17 (+0.2, n=6029) | 2.35 (-1.8, n=12624) | 1.57 (-1.1, n=12219) |
| 0-24 h | 2.01 (-0.2, n=4322) | 1.12 (+0.1, n=2181) | 2.23 (-1.7, n=4387) | 1.30 (-0.9, n=4278) |
| 25-48 h | 2.11 (-0.2, n=3979) | 1.15 (+0.1, n=2010) | 2.37 (-1.8, n=4065) | 1.41 (-1.0, n=3935) |
| 49-72 h | 2.19 (-0.0, n=3614) | 1.24 (+0.3, n=1838) | 2.47 (-1.9, n=4172) | 2.02 (-1.5, n=4006) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.20 (+2.2, n=3330) | 0.97 (+0.7, n=1686) | 1.58 (-1.5, n=3526) | 1.45 (-1.2, n=3419) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=443) | 2.25 (-0.1, n=418) |
| Makarska | 3.11 (-3.1, n=3330) | 1.37 (-0.1, n=1686) | 4.43 (-4.4, n=3526) | 2.15 (-2.1, n=3419) |
| Hvar | 1.07 (-0.1, n=3305) | 1.00 (+0.0, n=1673) | 1.20 (-0.5, n=3499) | 1.25 (-0.8, n=3393) |
| Komiža | 1.82 (+1.4, n=1537) | 1.27 (-0.1, n=774) | 1.75 (+0.7, n=1630) | 1.07 (-0.1, n=1570) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6393) | caught 66%, false 54%, 0.11 mm (n=3166) | caught 92%, false 76%, 0.19 mm (n=6748) | caught 57%, false 62%, 0.10 mm (n=6695) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2300) | caught 65%, false 42%, 0.14 mm (n=1138) | caught 92%, false 70%, 0.23 mm (n=2336) | caught 60%, false 51%, 0.14 mm (n=2324) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2114) | caught 67%, false 58%, 0.13 mm (n=1048) | caught 94%, false 73%, 0.19 mm (n=2156) | caught 55%, false 59%, 0.10 mm (n=2135) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1979) | caught 67%, false 73%, 0.06 mm (n=980) | caught 86%, false 87%, 0.14 mm (n=2256) | caught 48%, false 84%, 0.07 mm (n=2236) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16320) | caught 41%, false 39%, 0.20 mm (n=8070) | caught 77%, false 55%, 0.24 mm (n=17255) | caught 46%, false 43%, 0.21 mm (n=17095) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=5920) | caught 44%, false 29%, 0.31 mm (n=2930) | caught 79%, false 46%, 0.33 mm (n=6015) | caught 49%, false 33%, 0.31 mm (n=5980) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5440) | caught 41%, false 42%, 0.18 mm (n=2690) | caught 79%, false 55%, 0.26 mm (n=5560) | caught 46%, false 45%, 0.22 mm (n=5500) |
| 49-72 h | caught 33%, false 45%, 0.09 mm (n=4960) | caught 31%, false 57%, 0.10 mm (n=2450) | caught 68%, false 69%, 0.13 mm (n=5680) | caught 42%, false 58%, 0.09 mm (n=5615) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3109) | 1.81 (-0.9, n=1686) | 1.86 (-1.3, n=3526) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
