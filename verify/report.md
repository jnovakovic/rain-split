# Forecast check

Updated 2026-12-23T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.87 (-0.3, n=3116) | 1.13 (+0.4, n=1619) | 1.87 (-1.4, n=3440) | 1.40 (-1.0, n=3036) |
| 0-24 h | 1.64 (-0.2, n=1382) | 0.99 (+0.1, n=711) | 1.71 (-1.3, n=1455) | 1.19 (-0.9, n=1338) |
| 25-48 h | 1.97 (-0.5, n=1039) | 1.05 (+0.3, n=540) | 1.91 (-1.4, n=1125) | 1.43 (-1.0, n=995) |
| 49-72 h | 2.20 (-0.0, n=695) | 1.51 (+1.0, n=368) | 2.09 (-1.4, n=860) | 1.72 (-1.0, n=703) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=864) | 1.29 (+1.3, n=450) | 0.85 (-0.8, n=954) | 0.99 (-0.5, n=843) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=126) | 1.47 (-0.7, n=109) |
| Makarska | 2.79 (-2.8, n=864) | 1.14 (-0.0, n=450) | 3.77 (-3.8, n=954) | 1.94 (-1.9, n=843) |
| Hvar | 0.97 (-0.4, n=863) | 0.83 (+0.0, n=449) | 0.91 (-0.5, n=952) | 1.30 (-1.0, n=842) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.87 (+1.0, n=454) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.32 mm (n=1449) | caught 61%, false 40%, 0.38 mm (n=694) | caught 90%, false 64%, 0.40 mm (n=1604) | caught 52%, false 55%, 0.33 mm (n=1543) |
| 0-24 h | caught 36%, false 44%, 0.45 mm (n=652) | caught 63%, false 30%, 0.40 mm (n=314) | caught 91%, false 61%, 0.51 mm (n=692) | caught 59%, false 48%, 0.42 mm (n=676) |
| 25-48 h | caught 10%, false 72%, 0.30 mm (n=466) | caught 61%, false 50%, 0.46 mm (n=224) | caught 93%, false 60%, 0.42 mm (n=508) | caught 51%, false 56%, 0.37 mm (n=487) |
| 49-72 h | caught 11%, false 60%, 0.08 mm (n=331) | caught 33%, false 70%, 0.21 mm (n=156) | caught 72%, false 82%, 0.21 mm (n=404) | caught 12%, false 91%, 0.14 mm (n=380) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.72 mm (n=3960) | caught 50%, false 35%, 0.69 mm (n=1890) | caught 87%, false 52%, 0.69 mm (n=4395) | caught 51%, false 40%, 0.69 mm (n=4215) |
| 0-24 h | caught 41%, false 29%, 0.98 mm (n=1800) | caught 51%, false 25%, 0.89 mm (n=870) | caught 85%, false 42%, 0.85 mm (n=1905) | caught 54%, false 30%, 0.90 mm (n=1860) |
| 25-48 h | caught 19%, false 57%, 0.70 mm (n=1320) | caught 54%, false 40%, 0.62 mm (n=630) | caught 90%, false 53%, 0.76 mm (n=1440) | caught 51%, false 45%, 0.74 mm (n=1380) |
| 49-72 h | caught 10%, false 80%, 0.21 mm (n=840) | caught 25%, false 82%, 0.34 mm (n=390) | caught 82%, false 78%, 0.32 mm (n=1050) | caught 28%, false 78%, 0.24 mm (n=975) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.84 (-0.1, n=843) | 1.65 (-0.2, n=450) | 1.74 (-1.0, n=954) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
