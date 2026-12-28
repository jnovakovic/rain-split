# Forecast check

Updated 2026-12-28T18:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.02 (-0.1, n=8084) | 1.15 (+0.1, n=4103) | 2.49 (-2.0, n=8611) | 1.62 (-1.2, n=8210) |
| 0-24 h | 1.92 (-0.2, n=3038) | 1.07 (-0.1, n=1539) | 2.27 (-1.8, n=3106) | 1.33 (-1.0, n=2994) |
| 25-48 h | 2.05 (-0.2, n=2695) | 1.12 (+0.0, n=1368) | 2.52 (-2.1, n=2781) | 1.44 (-1.0, n=2651) |
| 49-72 h | 2.11 (+0.0, n=2351) | 1.27 (+0.2, n=1196) | 2.70 (-2.2, n=2724) | 2.13 (-1.6, n=2565) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.11 (+2.1, n=2256) | 0.94 (+0.6, n=1146) | 1.64 (-1.6, n=2401) | 1.64 (-1.4, n=2294) |
| Sinj | 2.15 (-1.2, n=282) | 1.83 (-0.6, n=144) | 3.55 (-3.5, n=303) | 1.97 (-0.8, n=282) |
| Makarska | 2.90 (-2.9, n=2256) | 1.29 (-0.2, n=1146) | 4.80 (-4.8, n=2401) | 2.09 (-2.0, n=2294) |
| Hvar | 1.07 (-0.1, n=2255) | 1.04 (-0.1, n=1145) | 1.19 (-0.7, n=2399) | 1.29 (-0.8, n=2293) |
| Komiža | 1.93 (+1.4, n=1035) | 1.33 (-0.1, n=522) | 1.83 (+0.7, n=1107) | 1.14 (-0.1, n=1047) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4233) | caught 61%, false 42%, 0.13 mm (n=2086) | caught 90%, false 64%, 0.15 mm (n=4498) | caught 52%, false 55%, 0.12 mm (n=4445) |
| 0-24 h | caught 36%, false 44%, 0.19 mm (n=1580) | caught 63%, false 33%, 0.16 mm (n=778) | caught 91%, false 62%, 0.22 mm (n=1616) | caught 59%, false 48%, 0.18 mm (n=1604) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1394) | caught 61%, false 50%, 0.15 mm (n=688) | caught 93%, false 61%, 0.15 mm (n=1436) | caught 51%, false 56%, 0.13 mm (n=1415) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1259) | caught 33%, false 70%, 0.05 mm (n=620) | caught 72%, false 82%, 0.06 mm (n=1446) | caught 12%, false 92%, 0.04 mm (n=1426) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.27 mm (n=10920) | caught 44%, false 35%, 0.25 mm (n=5370) | caught 78%, false 52%, 0.27 mm (n=11630) | caught 45%, false 41%, 0.26 mm (n=11470) |
| 0-24 h | caught 38%, false 29%, 0.43 mm (n=4120) | caught 48%, false 26%, 0.39 mm (n=2030) | caught 81%, false 43%, 0.39 mm (n=4215) | caught 50%, false 31%, 0.40 mm (n=4180) |
| 25-48 h | caught 17%, false 57%, 0.26 mm (n=3640) | caught 45%, false 40%, 0.22 mm (n=1790) | caught 81%, false 53%, 0.30 mm (n=3760) | caught 45%, false 46%, 0.28 mm (n=3700) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3160) | caught 12%, false 82%, 0.09 mm (n=1550) | caught 52%, false 79%, 0.10 mm (n=3655) | caught 16%, false 79%, 0.07 mm (n=3590) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-1.0, n=2119) | 1.88 (-1.1, n=1146) | 1.91 (-1.4, n=2401) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
