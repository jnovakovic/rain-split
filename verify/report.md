# Forecast check

Updated 2026-12-31T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.12 (-0.1, n=11363) | 1.18 (+0.2, n=5753) | 2.38 (-1.8, n=12057) | 1.58 (-1.2, n=11642) |
| 0-24 h | 2.03 (-0.1, n=4138) | 1.12 (+0.1, n=2089) | 2.24 (-1.7, n=4209) | 1.30 (-0.9, n=4094) |
| 25-48 h | 2.13 (-0.1, n=3795) | 1.16 (+0.2, n=1918) | 2.39 (-1.8, n=3881) | 1.42 (-1.0, n=3751) |
| 49-72 h | 2.21 (+0.0, n=3430) | 1.26 (+0.3, n=1746) | 2.50 (-1.9, n=3967) | 2.04 (-1.5, n=3797) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.26 (+2.2, n=3174) | 0.97 (+0.7, n=1608) | 1.60 (-1.5, n=3365) | 1.47 (-1.2, n=3256) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=430) | 2.29 (-0.0, n=405) |
| Makarska | 3.09 (-3.1, n=3174) | 1.36 (-0.1, n=1608) | 4.47 (-4.5, n=3365) | 2.13 (-2.0, n=3256) |
| Hvar | 1.08 (-0.1, n=3149) | 1.01 (+0.0, n=1595) | 1.20 (-0.5, n=3339) | 1.27 (-0.8, n=3230) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1558) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 65%, 0.08 mm (n=6081) | caught 61%, false 54%, 0.09 mm (n=3010) | caught 90%, false 77%, 0.14 mm (n=6426) | caught 51%, false 63%, 0.09 mm (n=6369) |
| 0-24 h | caught 37%, false 51%, 0.14 mm (n=2196) | caught 63%, false 39%, 0.12 mm (n=1086) | caught 91%, false 70%, 0.19 mm (n=2234) | caught 57%, false 50%, 0.13 mm (n=2220) |
| 25-48 h | caught 11%, false 82%, 0.07 mm (n=2010) | caught 63%, false 59%, 0.11 mm (n=996) | caught 93%, false 74%, 0.14 mm (n=2052) | caught 49%, false 61%, 0.09 mm (n=2031) |
| 49-72 h | caught 17%, false 89%, 0.02 mm (n=1875) | caught 36%, false 86%, 0.04 mm (n=928) | caught 76%, false 92%, 0.09 mm (n=2140) | caught 14%, false 96%, 0.04 mm (n=2118) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 41%, 0.20 mm (n=15540) | caught 37%, false 41%, 0.18 mm (n=7680) | caught 76%, false 58%, 0.22 mm (n=16450) | caught 43%, false 47%, 0.20 mm (n=16280) |
| 0-24 h | caught 38%, false 30%, 0.32 mm (n=5660) | caught 43%, false 29%, 0.29 mm (n=2800) | caught 79%, false 48%, 0.30 mm (n=5760) | caught 48%, false 35%, 0.30 mm (n=5720) |
| 25-48 h | caught 21%, false 54%, 0.19 mm (n=5180) | caught 37%, false 46%, 0.17 mm (n=2560) | caught 78%, false 58%, 0.24 mm (n=5300) | caught 42%, false 50%, 0.21 mm (n=5240) |
| 49-72 h | caught 21%, false 59%, 0.05 mm (n=4700) | caught 16%, false 76%, 0.07 mm (n=2320) | caught 59%, false 77%, 0.10 mm (n=5390) | caught 29%, false 72%, 0.06 mm (n=5320) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2966) | 1.82 (-0.9, n=1608) | 1.86 (-1.3, n=3365) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
