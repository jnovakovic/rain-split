# Forecast check

Updated 2026-12-29T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.15 (-0.0, n=9329) | 1.20 (+0.2, n=4733) | 2.47 (-1.8, n=9929) | 1.60 (-1.2, n=9519) |
| 0-24 h | 2.06 (-0.1, n=3458) | 1.12 (+0.1, n=1749) | 2.29 (-1.7, n=3528) | 1.32 (-0.9, n=3414) |
| 25-48 h | 2.16 (-0.1, n=3115) | 1.18 (+0.2, n=1578) | 2.49 (-1.9, n=3201) | 1.44 (-1.0, n=3071) |
| 49-72 h | 2.25 (+0.1, n=2756) | 1.31 (+0.3, n=1406) | 2.66 (-2.0, n=3200) | 2.09 (-1.6, n=3034) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.27 (+2.3, n=2600) | 0.93 (+0.6, n=1320) | 1.69 (-1.6, n=2765) | 1.61 (-1.4, n=2656) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=354) | 2.25 (-0.2, n=331) |
| Makarska | 3.04 (-3.0, n=2600) | 1.33 (-0.0, n=1320) | 4.57 (-4.6, n=2765) | 2.08 (-2.0, n=2656) |
| Hvar | 1.13 (+0.0, n=2599) | 1.12 (+0.1, n=1319) | 1.27 (-0.4, n=2763) | 1.24 (-0.7, n=2655) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1282) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4929) | caught 61%, false 42%, 0.11 mm (n=2434) | caught 90%, false 64%, 0.13 mm (n=5226) | caught 52%, false 55%, 0.10 mm (n=5169) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1812) | caught 63%, false 33%, 0.14 mm (n=894) | caught 91%, false 62%, 0.19 mm (n=1850) | caught 59%, false 48%, 0.15 mm (n=1836) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1626) | caught 61%, false 50%, 0.13 mm (n=804) | caught 93%, false 61%, 0.13 mm (n=1668) | caught 51%, false 56%, 0.11 mm (n=1647) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1491) | caught 33%, false 70%, 0.04 mm (n=736) | caught 72%, false 82%, 0.05 mm (n=1708) | caught 12%, false 92%, 0.03 mm (n=1686) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12660) | caught 44%, false 35%, 0.21 mm (n=6240) | caught 78%, false 52%, 0.23 mm (n=13450) | caught 45%, false 41%, 0.23 mm (n=13280) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4700) | caught 48%, false 26%, 0.34 mm (n=2320) | caught 81%, false 43%, 0.34 mm (n=4800) | caught 50%, false 31%, 0.36 mm (n=4760) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4220) | caught 45%, false 40%, 0.19 mm (n=2080) | caught 81%, false 53%, 0.26 mm (n=4340) | caught 45%, false 46%, 0.24 mm (n=4280) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3740) | caught 12%, false 82%, 0.08 mm (n=1840) | caught 52%, false 79%, 0.09 mm (n=4310) | caught 16%, false 79%, 0.06 mm (n=4240) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2438) | 1.80 (-1.0, n=1320) | 1.79 (-1.2, n=2765) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
