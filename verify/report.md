# Forecast check

Updated 2026-12-25T02:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4289) | 1.09 (+0.2, n=2207) | 2.15 (-1.7, n=4648) | 1.51 (-1.1, n=4263) |
| 0-24 h | 1.73 (-0.3, n=1771) | 0.98 (+0.0, n=907) | 1.92 (-1.5, n=1832) | 1.23 (-1.0, n=1730) |
| 25-48 h | 2.00 (-0.4, n=1431) | 1.03 (+0.2, n=736) | 2.19 (-1.7, n=1517) | 1.43 (-1.1, n=1387) |
| 49-72 h | 2.17 (-0.1, n=1087) | 1.33 (+0.6, n=564) | 2.42 (-1.9, n=1299) | 2.02 (-1.4, n=1146) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.9, n=1199) | 1.11 (+1.1, n=618) | 1.07 (-1.0, n=1298) | 1.30 (-0.9, n=1194) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.82 (-2.8, n=164) | 1.83 (-0.7, n=146) |
| Makarska | 2.93 (-2.9, n=1199) | 1.11 (-0.2, n=618) | 4.37 (-4.4, n=1298) | 2.03 (-2.0, n=1194) |
| Hvar | 0.98 (-0.4, n=1198) | 0.88 (-0.2, n=617) | 1.04 (-0.7, n=1296) | 1.30 (-1.0, n=1193) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=592) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.22 mm (n=2119) | caught 61%, false 42%, 0.26 mm (n=1030) | caught 90%, false 64%, 0.29 mm (n=2292) | caught 52%, false 55%, 0.23 mm (n=2245) |
| 0-24 h | caught 36%, false 44%, 0.34 mm (n=874) | caught 63%, false 33%, 0.30 mm (n=426) | caught 91%, false 62%, 0.39 mm (n=906) | caught 59%, false 48%, 0.31 mm (n=900) |
| 25-48 h | caught 10%, false 73%, 0.20 mm (n=690) | caught 61%, false 50%, 0.31 mm (n=336) | caught 93%, false 61%, 0.30 mm (n=732) | caught 51%, false 56%, 0.25 mm (n=711) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=555) | caught 33%, false 70%, 0.12 mm (n=268) | caught 72%, false 82%, 0.13 mm (n=654) | caught 12%, false 92%, 0.08 mm (n=634) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.52 mm (n=5635) | caught 45%, false 35%, 0.49 mm (n=2730) | caught 80%, false 52%, 0.51 mm (n=6115) | caught 46%, false 40%, 0.50 mm (n=5970) |
| 0-24 h | caught 39%, false 29%, 0.76 mm (n=2355) | caught 48%, false 26%, 0.69 mm (n=1150) | caught 83%, false 43%, 0.67 mm (n=2440) | caught 51%, false 30%, 0.70 mm (n=2420) |
| 25-48 h | caught 17%, false 57%, 0.50 mm (n=1880) | caught 46%, false 40%, 0.44 mm (n=910) | caught 83%, false 53%, 0.56 mm (n=2000) | caught 46%, false 45%, 0.54 mm (n=1940) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1400) | caught 14%, false 82%, 0.22 mm (n=670) | caught 56%, false 78%, 0.22 mm (n=1675) | caught 17%, false 79%, 0.16 mm (n=1610) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.3, n=1150) | 1.72 (-0.5, n=618) | 1.77 (-1.0, n=1298) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
