# Forecast check

Updated 2026-12-24T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=3296) | 1.11 (+0.4, n=1703) | 1.92 (-1.4, n=3632) | 1.42 (-1.0, n=3225) |
| 0-24 h | 1.66 (-0.2, n=1442) | 0.98 (+0.1, n=735) | 1.76 (-1.3, n=1521) | 1.20 (-0.9, n=1398) |
| 25-48 h | 1.98 (-0.4, n=1099) | 1.04 (+0.3, n=570) | 1.96 (-1.5, n=1185) | 1.43 (-1.1, n=1055) |
| 49-72 h | 2.21 (-0.1, n=755) | 1.45 (+0.9, n=398) | 2.16 (-1.5, n=926) | 1.78 (-1.1, n=772) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.93 (+1.9, n=924) | 1.27 (+1.3, n=478) | 0.85 (-0.8, n=1017) | 1.08 (-0.6, n=906) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.59 (-2.6, n=127) | 1.47 (-0.7, n=109) |
| Makarska | 2.80 (-2.8, n=924) | 1.12 (+0.0, n=478) | 3.92 (-3.9, n=1017) | 1.89 (-1.9, n=906) |
| Hvar | 0.96 (-0.4, n=923) | 0.82 (+0.0, n=477) | 0.94 (-0.6, n=1015) | 1.32 (-1.0, n=905) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.88 (+1.0, n=456) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.29 mm (n=1569) | caught 61%, false 40%, 0.35 mm (n=750) | caught 90%, false 64%, 0.37 mm (n=1730) | caught 52%, false 55%, 0.31 mm (n=1669) |
| 0-24 h | caught 36%, false 44%, 0.43 mm (n=692) | caught 63%, false 30%, 0.38 mm (n=330) | caught 91%, false 61%, 0.48 mm (n=734) | caught 59%, false 48%, 0.39 mm (n=716) |
| 25-48 h | caught 10%, false 72%, 0.28 mm (n=506) | caught 61%, false 50%, 0.42 mm (n=244) | caught 93%, false 60%, 0.39 mm (n=548) | caught 51%, false 56%, 0.34 mm (n=527) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=371) | caught 33%, false 70%, 0.18 mm (n=176) | caught 72%, false 82%, 0.19 mm (n=448) | caught 12%, false 91%, 0.12 mm (n=426) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.67 mm (n=4260) | caught 50%, false 35%, 0.64 mm (n=2030) | caught 87%, false 52%, 0.65 mm (n=4710) | caught 51%, false 40%, 0.64 mm (n=4530) |
| 0-24 h | caught 41%, false 29%, 0.93 mm (n=1900) | caught 51%, false 25%, 0.85 mm (n=910) | caught 85%, false 42%, 0.80 mm (n=2010) | caught 54%, false 30%, 0.85 mm (n=1960) |
| 25-48 h | caught 19%, false 57%, 0.65 mm (n=1420) | caught 54%, false 40%, 0.57 mm (n=680) | caught 90%, false 53%, 0.71 mm (n=1540) | caught 51%, false 45%, 0.69 mm (n=1480) |
| 49-72 h | caught 10%, false 80%, 0.19 mm (n=940) | caught 25%, false 82%, 0.30 mm (n=440) | caught 82%, false 78%, 0.29 mm (n=1160) | caught 28%, false 78%, 0.21 mm (n=1090) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.84 (-0.1, n=898) | 1.66 (-0.2, n=478) | 1.73 (-0.9, n=1017) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
