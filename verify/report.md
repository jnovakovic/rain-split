# Forecast check

Updated 2026-12-28T20:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.03 (-0.1, n=8240) | 1.15 (+0.1, n=4181) | 2.49 (-2.0, n=8754) | 1.62 (-1.2, n=8370) |
| 0-24 h | 1.94 (-0.1, n=3090) | 1.07 (-0.0, n=1565) | 2.27 (-1.8, n=3136) | 1.33 (-1.0, n=3046) |
| 25-48 h | 2.06 (-0.1, n=2747) | 1.13 (+0.1, n=1394) | 2.52 (-2.0, n=2833) | 1.45 (-1.0, n=2703) |
| 49-72 h | 2.13 (+0.1, n=2403) | 1.28 (+0.2, n=1222) | 2.70 (-2.2, n=2785) | 2.13 (-1.6, n=2621) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.12 (+2.1, n=2292) | 0.93 (+0.6, n=1164) | 1.67 (-1.6, n=2434) | 1.66 (-1.4, n=2331) |
| Sinj | 2.14 (-1.0, n=294) | 1.88 (-0.5, n=150) | 3.44 (-3.3, n=314) | 1.99 (-0.6, n=294) |
| Makarska | 2.90 (-2.9, n=2292) | 1.29 (-0.2, n=1164) | 4.78 (-4.8, n=2434) | 2.08 (-2.0, n=2331) |
| Hvar | 1.07 (-0.1, n=2291) | 1.04 (-0.1, n=1163) | 1.19 (-0.7, n=2432) | 1.28 (-0.8, n=2330) |
| Komiža | 2.03 (+1.5, n=1071) | 1.35 (+0.0, n=540) | 1.89 (+0.8, n=1140) | 1.18 (+0.0, n=1084) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4305) | caught 61%, false 42%, 0.12 mm (n=2122) | caught 90%, false 64%, 0.14 mm (n=4564) | caught 52%, false 55%, 0.11 mm (n=4519) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1604) | caught 63%, false 33%, 0.16 mm (n=790) | caught 91%, false 62%, 0.22 mm (n=1630) | caught 59%, false 48%, 0.17 mm (n=1628) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1418) | caught 61%, false 50%, 0.15 mm (n=700) | caught 93%, false 61%, 0.15 mm (n=1460) | caught 51%, false 56%, 0.12 mm (n=1439) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1283) | caught 33%, false 70%, 0.05 mm (n=632) | caught 72%, false 82%, 0.06 mm (n=1474) | caught 12%, false 92%, 0.04 mm (n=1452) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.26 mm (n=11100) | caught 44%, false 35%, 0.24 mm (n=5460) | caught 78%, false 52%, 0.27 mm (n=11795) | caught 45%, false 41%, 0.26 mm (n=11655) |
| 0-24 h | caught 38%, false 29%, 0.43 mm (n=4180) | caught 48%, false 26%, 0.38 mm (n=2060) | caught 81%, false 43%, 0.39 mm (n=4250) | caught 50%, false 31%, 0.40 mm (n=4240) |
| 25-48 h | caught 17%, false 57%, 0.25 mm (n=3700) | caught 45%, false 40%, 0.22 mm (n=1820) | caught 81%, false 53%, 0.29 mm (n=3820) | caught 45%, false 46%, 0.28 mm (n=3760) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3220) | caught 12%, false 82%, 0.09 mm (n=1580) | caught 52%, false 79%, 0.10 mm (n=3725) | caught 16%, false 79%, 0.07 mm (n=3655) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-1.0, n=2152) | 1.89 (-1.1, n=1164) | 1.91 (-1.3, n=2434) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
