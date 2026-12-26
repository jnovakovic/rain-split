# Forecast check

Updated 2026-12-26T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.99 (-0.4, n=5720) | 1.08 (-0.0, n=2921) | 2.34 (-1.9, n=6149) | 1.65 (-1.3, n=5748) |
| 0-24 h | 1.82 (-0.3, n=2250) | 0.99 (-0.1, n=1145) | 2.12 (-1.7, n=2319) | 1.35 (-1.1, n=2206) |
| 25-48 h | 2.06 (-0.5, n=1907) | 1.04 (-0.0, n=974) | 2.37 (-2.0, n=1993) | 1.54 (-1.2, n=1863) |
| 49-72 h | 2.15 (-0.2, n=1563) | 1.25 (+0.2, n=802) | 2.58 (-2.1, n=1837) | 2.17 (-1.7, n=1679) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1596) | 0.99 (+0.8, n=816) | 1.40 (-1.3, n=1715) | 1.61 (-1.3, n=1606) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.18 (-3.2, n=215) | 1.72 (-0.9, n=196) |
| Makarska | 3.18 (-3.2, n=1596) | 1.14 (-0.4, n=816) | 4.75 (-4.8, n=1715) | 2.26 (-2.2, n=1606) |
| Hvar | 1.01 (-0.3, n=1595) | 0.95 (-0.3, n=815) | 1.06 (-0.7, n=1713) | 1.33 (-1.0, n=1605) |
| Komiža | 1.81 (+1.2, n=735) | 1.29 (-0.1, n=372) | 1.66 (+0.8, n=791) | 1.12 (-0.1, n=735) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2913) | caught 61%, false 42%, 0.18 mm (n=1426) | caught 90%, false 64%, 0.21 mm (n=3126) | caught 52%, false 55%, 0.17 mm (n=3069) |
| 0-24 h | caught 36%, false 44%, 0.26 mm (n=1140) | caught 63%, false 33%, 0.23 mm (n=558) | caught 91%, false 62%, 0.30 mm (n=1178) | caught 59%, false 48%, 0.24 mm (n=1164) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=954) | caught 61%, false 50%, 0.22 mm (n=468) | caught 93%, false 61%, 0.22 mm (n=996) | caught 51%, false 56%, 0.18 mm (n=975) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=819) | caught 33%, false 70%, 0.08 mm (n=400) | caught 72%, false 82%, 0.09 mm (n=952) | caught 12%, false 92%, 0.06 mm (n=930) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.38 mm (n=7620) | caught 45%, false 35%, 0.36 mm (n=3720) | caught 79%, false 52%, 0.38 mm (n=8200) | caught 46%, false 41%, 0.37 mm (n=8030) |
| 0-24 h | caught 39%, false 29%, 0.59 mm (n=3020) | caught 48%, false 26%, 0.53 mm (n=1480) | caught 82%, false 43%, 0.52 mm (n=3120) | caught 51%, false 31%, 0.55 mm (n=3080) |
| 25-48 h | caught 17%, false 57%, 0.37 mm (n=2540) | caught 46%, false 40%, 0.32 mm (n=1240) | caught 83%, false 53%, 0.42 mm (n=2660) | caught 46%, false 46%, 0.40 mm (n=2600) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2060) | caught 14%, false 82%, 0.15 mm (n=1000) | caught 56%, false 79%, 0.15 mm (n=2420) | caught 17%, false 79%, 0.11 mm (n=2350) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.8, n=1514) | 1.88 (-0.8, n=816) | 2.00 (-1.4, n=1715) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
