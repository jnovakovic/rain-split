# Forecast check

Updated 2026-12-22T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.74 (-0.4, n=2120) | 1.06 (+0.2, n=1121) | 1.74 (-1.4, n=2397) | 1.37 (-0.9, n=2001) |
| 0-24 h | 1.47 (-0.3, n=1050) | 0.95 (+0.0, n=545) | 1.60 (-1.3, n=1120) | 1.19 (-0.9, n=1006) |
| 25-48 h | 1.85 (-0.6, n=707) | 0.97 (+0.2, n=374) | 1.74 (-1.3, n=793) | 1.40 (-1.0, n=663) |
| 49-72 h | 2.27 (-0.2, n=363) | 1.50 (+0.9, n=202) | 2.05 (-1.5, n=484) | 1.83 (-0.8, n=332) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.62 (+1.6, n=588) | 1.29 (+1.3, n=312) | 0.85 (-0.8, n=665) | 1.00 (-0.4, n=556) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=88) | 1.22 (-1.2, n=72) |
| Makarska | 2.79 (-2.8, n=588) | 1.09 (-0.2, n=312) | 3.55 (-3.5, n=665) | 2.00 (-2.0, n=556) |
| Hvar | 0.88 (-0.3, n=587) | 0.79 (-0.0, n=311) | 0.81 (-0.5, n=663) | 1.19 (-0.7, n=555) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.40 (+0.6, n=316) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 25%, false 39%, 0.62 mm (n=642) | caught 60%, false 30%, 0.64 mm (n=294) | caught 89%, false 54%, 0.69 mm (n=756) | caught 53%, false 49%, 0.62 mm (n=703) |
| 0-24 h | caught 36%, false 33%, 0.70 mm (n=376) | caught 63%, false 25%, 0.54 mm (n=176) | caught 90%, false 54%, 0.72 mm (n=418) | caught 59%, false 44%, 0.63 mm (n=400) |
| 25-48 h | caught 7%, false 69%, 0.59 mm (n=190) | caught 59%, false 39%, 0.88 mm (n=86) | caught 92%, false 49%, 0.76 mm (n=232) | caught 50%, false 49%, 0.70 mm (n=211) |
| 49-72 h | caught 0%, false 100%, 0.25 mm (n=76) | caught 29%, false 50%, 0.47 mm (n=32) | caught 68%, false 74%, 0.43 mm (n=106) | caught 11%, false 92%, 0.42 mm (n=92) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.11 mm (n=2580) | caught 50%, false 32%, 1.06 mm (n=1200) | caught 87%, false 50%, 1.02 mm (n=2950) | caught 51%, false 39%, 1.05 mm (n=2780) |
| 0-24 h | caught 41%, false 29%, 1.32 mm (n=1340) | caught 51%, false 25%, 1.21 mm (n=640) | caught 85%, false 41%, 1.11 mm (n=1440) | caught 54%, false 30%, 1.19 mm (n=1400) |
| 25-48 h | caught 19%, false 57%, 1.07 mm (n=860) | caught 54%, false 39%, 0.97 mm (n=400) | caught 90%, false 51%, 1.11 mm (n=980) | caught 51%, false 45%, 1.11 mm (n=920) |
| 49-72 h | caught 10%, false 79%, 0.47 mm (n=380) | caught 25%, false 71%, 0.65 mm (n=160) | caught 82%, false 75%, 0.61 mm (n=530) | caught 28%, false 74%, 0.49 mm (n=460) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (+0.1, n=584) | 1.80 (+0.0, n=312) | 1.96 (-1.2, n=665) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
