# Forecast check

Updated 2026-12-28T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.04 (-0.1, n=7832) | 1.15 (+0.1, n=3977) | 2.50 (-2.0, n=8345) | 1.63 (-1.2, n=7948) |
| 0-24 h | 1.94 (-0.2, n=2954) | 1.07 (-0.1, n=1497) | 2.28 (-1.8, n=3019) | 1.34 (-1.0, n=2910) |
| 25-48 h | 2.07 (-0.2, n=2611) | 1.13 (+0.1, n=1326) | 2.53 (-2.1, n=2697) | 1.46 (-1.0, n=2567) |
| 49-72 h | 2.14 (+0.0, n=2267) | 1.28 (+0.2, n=1154) | 2.71 (-2.2, n=2629) | 2.16 (-1.6, n=2471) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=2184) | 0.95 (+0.6, n=1110) | 1.65 (-1.6, n=2326) | 1.66 (-1.4, n=2219) |
| Sinj | 2.14 (-1.1, n=270) | 1.81 (-0.6, n=138) | 3.53 (-3.5, n=291) | 1.96 (-0.7, n=270) |
| Makarska | 2.95 (-2.9, n=2184) | 1.29 (-0.2, n=1110) | 4.84 (-4.8, n=2326) | 2.12 (-2.0, n=2219) |
| Hvar | 1.07 (-0.1, n=2183) | 1.05 (-0.1, n=1109) | 1.18 (-0.7, n=2324) | 1.31 (-0.8, n=2218) |
| Komiža | 1.96 (+1.5, n=1011) | 1.33 (-0.0, n=510) | 1.82 (+0.8, n=1078) | 1.15 (-0.0, n=1022) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4089) | caught 61%, false 42%, 0.13 mm (n=2014) | caught 90%, false 64%, 0.15 mm (n=4348) | caught 52%, false 55%, 0.12 mm (n=4295) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1532) | caught 63%, false 33%, 0.17 mm (n=754) | caught 91%, false 62%, 0.22 mm (n=1568) | caught 59%, false 48%, 0.18 mm (n=1556) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1346) | caught 61%, false 50%, 0.16 mm (n=664) | caught 93%, false 61%, 0.16 mm (n=1388) | caught 51%, false 56%, 0.13 mm (n=1367) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1211) | caught 33%, false 70%, 0.05 mm (n=596) | caught 72%, false 82%, 0.06 mm (n=1392) | caught 12%, false 92%, 0.04 mm (n=1372) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.28 mm (n=10560) | caught 44%, false 35%, 0.26 mm (n=5190) | caught 78%, false 52%, 0.28 mm (n=11255) | caught 45%, false 41%, 0.27 mm (n=11095) |
| 0-24 h | caught 38%, false 29%, 0.45 mm (n=4000) | caught 48%, false 26%, 0.40 mm (n=1970) | caught 81%, false 43%, 0.40 mm (n=4095) | caught 50%, false 31%, 0.42 mm (n=4060) |
| 25-48 h | caught 17%, false 57%, 0.27 mm (n=3520) | caught 45%, false 40%, 0.23 mm (n=1730) | caught 81%, false 53%, 0.31 mm (n=3640) | caught 45%, false 46%, 0.29 mm (n=3580) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=3040) | caught 12%, false 82%, 0.10 mm (n=1490) | caught 52%, false 79%, 0.11 mm (n=3520) | caught 16%, false 79%, 0.08 mm (n=3455) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.05 (-1.0, n=2053) | 1.91 (-1.1, n=1110) | 1.93 (-1.4, n=2326) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
