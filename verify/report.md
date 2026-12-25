# Forecast check

Updated 2026-12-25T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.95 (-0.3, n=4400) | 1.08 (+0.2, n=2261) | 2.19 (-1.7, n=4777) | 1.52 (-1.2, n=4374) |
| 0-24 h | 1.76 (-0.2, n=1810) | 0.98 (+0.0, n=925) | 1.96 (-1.6, n=1883) | 1.24 (-1.0, n=1766) |
| 25-48 h | 2.02 (-0.4, n=1467) | 1.03 (+0.2, n=754) | 2.23 (-1.8, n=1553) | 1.44 (-1.1, n=1423) |
| 49-72 h | 2.19 (-0.1, n=1123) | 1.32 (+0.6, n=582) | 2.45 (-1.9, n=1341) | 2.04 (-1.5, n=1185) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=1236) | 1.09 (+1.1, n=636) | 1.15 (-1.1, n=1340) | 1.33 (-1.0, n=1231) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.84 (-2.8, n=165) | 1.83 (-0.7, n=146) |
| Makarska | 2.96 (-2.9, n=1236) | 1.09 (-0.2, n=636) | 4.44 (-4.4, n=1340) | 2.05 (-2.0, n=1231) |
| Hvar | 1.01 (-0.4, n=1235) | 0.90 (-0.1, n=635) | 1.03 (-0.7, n=1338) | 1.30 (-0.9, n=1230) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=594) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.21 mm (n=2193) | caught 61%, false 42%, 0.25 mm (n=1066) | caught 90%, false 64%, 0.27 mm (n=2376) | caught 52%, false 55%, 0.22 mm (n=2319) |
| 0-24 h | caught 36%, false 44%, 0.33 mm (n=900) | caught 63%, false 33%, 0.29 mm (n=438) | caught 91%, false 62%, 0.37 mm (n=938) | caught 59%, false 48%, 0.30 mm (n=924) |
| 25-48 h | caught 10%, false 73%, 0.20 mm (n=714) | caught 61%, false 50%, 0.30 mm (n=348) | caught 93%, false 61%, 0.29 mm (n=756) | caught 51%, false 56%, 0.24 mm (n=735) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=579) | caught 33%, false 70%, 0.12 mm (n=280) | caught 72%, false 82%, 0.12 mm (n=682) | caught 12%, false 92%, 0.08 mm (n=660) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.50 mm (n=5820) | caught 45%, false 35%, 0.47 mm (n=2820) | caught 79%, false 52%, 0.49 mm (n=6325) | caught 46%, false 40%, 0.49 mm (n=6155) |
| 0-24 h | caught 39%, false 29%, 0.74 mm (n=2420) | caught 48%, false 26%, 0.67 mm (n=1180) | caught 82%, false 43%, 0.65 mm (n=2520) | caught 51%, false 30%, 0.68 mm (n=2480) |
| 25-48 h | caught 17%, false 57%, 0.49 mm (n=1940) | caught 46%, false 40%, 0.43 mm (n=940) | caught 83%, false 53%, 0.54 mm (n=2060) | caught 46%, false 45%, 0.52 mm (n=2000) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1460) | caught 14%, false 82%, 0.21 mm (n=700) | caught 56%, false 78%, 0.21 mm (n=1745) | caught 17%, false 79%, 0.16 mm (n=1675) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.3, n=1184) | 1.71 (-0.5, n=636) | 1.76 (-1.0, n=1340) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
