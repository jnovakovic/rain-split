# Forecast check

Updated 2026-12-23T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.88 (-0.3, n=3152) | 1.12 (+0.4, n=1637) | 1.88 (-1.4, n=3473) | 1.39 (-1.0, n=3075) |
| 0-24 h | 1.64 (-0.2, n=1394) | 0.99 (+0.1, n=717) | 1.72 (-1.3, n=1464) | 1.19 (-0.9, n=1350) |
| 25-48 h | 1.97 (-0.4, n=1051) | 1.05 (+0.3, n=546) | 1.92 (-1.4, n=1137) | 1.43 (-1.0, n=1007) |
| 49-72 h | 2.20 (-0.0, n=707) | 1.50 (+1.0, n=374) | 2.10 (-1.4, n=872) | 1.73 (-1.0, n=718) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.9, n=876) | 1.29 (+1.3, n=456) | 0.85 (-0.8, n=965) | 1.01 (-0.5, n=856) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=126) | 1.47 (-0.7, n=109) |
| Makarska | 2.79 (-2.8, n=876) | 1.14 (+0.0, n=456) | 3.79 (-3.8, n=965) | 1.92 (-1.9, n=856) |
| Hvar | 0.97 (-0.4, n=875) | 0.83 (+0.0, n=455) | 0.90 (-0.5, n=963) | 1.29 (-1.0, n=855) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.87 (+1.0, n=454) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.31 mm (n=1473) | caught 61%, false 40%, 0.37 mm (n=706) | caught 90%, false 64%, 0.40 mm (n=1626) | caught 52%, false 55%, 0.33 mm (n=1569) |
| 0-24 h | caught 36%, false 44%, 0.45 mm (n=660) | caught 63%, false 30%, 0.40 mm (n=318) | caught 91%, false 61%, 0.50 mm (n=698) | caught 59%, false 48%, 0.41 mm (n=684) |
| 25-48 h | caught 10%, false 72%, 0.29 mm (n=474) | caught 61%, false 50%, 0.45 mm (n=228) | caught 93%, false 60%, 0.41 mm (n=516) | caught 51%, false 56%, 0.36 mm (n=495) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=339) | caught 33%, false 70%, 0.20 mm (n=160) | caught 72%, false 82%, 0.20 mm (n=412) | caught 12%, false 91%, 0.13 mm (n=390) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.71 mm (n=4020) | caught 50%, false 35%, 0.68 mm (n=1920) | caught 87%, false 52%, 0.68 mm (n=4450) | caught 51%, false 40%, 0.68 mm (n=4280) |
| 0-24 h | caught 41%, false 29%, 0.97 mm (n=1820) | caught 51%, false 25%, 0.88 mm (n=880) | caught 85%, false 42%, 0.84 mm (n=1920) | caught 54%, false 30%, 0.89 mm (n=1880) |
| 25-48 h | caught 19%, false 57%, 0.69 mm (n=1340) | caught 54%, false 40%, 0.61 mm (n=640) | caught 90%, false 53%, 0.75 mm (n=1460) | caught 51%, false 45%, 0.73 mm (n=1400) |
| 49-72 h | caught 10%, false 80%, 0.21 mm (n=860) | caught 25%, false 82%, 0.33 mm (n=400) | caught 82%, false 78%, 0.32 mm (n=1070) | caught 28%, false 78%, 0.23 mm (n=1000) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.83 (-0.1, n=854) | 1.65 (-0.2, n=456) | 1.74 (-1.0, n=965) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
