# Forecast check

Updated 2026-12-24T05:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.90 (-0.3, n=3368) | 1.10 (+0.4, n=1745) | 1.96 (-1.5, n=3701) | 1.43 (-1.0, n=3300) |
| 0-24 h | 1.67 (-0.2, n=1466) | 0.97 (+0.1, n=753) | 1.78 (-1.4, n=1539) | 1.21 (-0.9, n=1422) |
| 25-48 h | 1.99 (-0.4, n=1123) | 1.03 (+0.3, n=582) | 1.99 (-1.5, n=1209) | 1.44 (-1.1, n=1079) |
| 49-72 h | 2.21 (-0.1, n=779) | 1.43 (+0.9, n=410) | 2.21 (-1.6, n=953) | 1.81 (-1.2, n=799) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.95 (+1.9, n=948) | 1.25 (+1.2, n=492) | 0.87 (-0.8, n=1040) | 1.12 (-0.7, n=931) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.59 (-2.6, n=127) | 1.47 (-0.7, n=109) |
| Makarska | 2.81 (-2.8, n=948) | 1.10 (+0.0, n=492) | 3.99 (-4.0, n=1040) | 1.90 (-1.9, n=931) |
| Hvar | 0.97 (-0.4, n=947) | 0.83 (-0.0, n=491) | 0.95 (-0.6, n=1038) | 1.35 (-1.0, n=930) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.88 (+1.0, n=456) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.29 mm (n=1617) | caught 61%, false 40%, 0.34 mm (n=778) | caught 90%, false 64%, 0.36 mm (n=1776) | caught 52%, false 55%, 0.30 mm (n=1719) |
| 0-24 h | caught 36%, false 44%, 0.42 mm (n=708) | caught 63%, false 30%, 0.37 mm (n=342) | caught 91%, false 61%, 0.47 mm (n=746) | caught 59%, false 48%, 0.38 mm (n=732) |
| 25-48 h | caught 10%, false 72%, 0.27 mm (n=522) | caught 61%, false 50%, 0.41 mm (n=252) | caught 93%, false 60%, 0.38 mm (n=564) | caught 51%, false 56%, 0.33 mm (n=543) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=387) | caught 33%, false 70%, 0.18 mm (n=184) | caught 72%, false 82%, 0.18 mm (n=466) | caught 12%, false 91%, 0.12 mm (n=444) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.65 mm (n=4380) | caught 50%, false 35%, 0.62 mm (n=2100) | caught 87%, false 52%, 0.63 mm (n=4825) | caught 51%, false 40%, 0.63 mm (n=4655) |
| 0-24 h | caught 41%, false 29%, 0.91 mm (n=1940) | caught 51%, false 25%, 0.82 mm (n=940) | caught 85%, false 42%, 0.79 mm (n=2040) | caught 54%, false 30%, 0.83 mm (n=2000) |
| 25-48 h | caught 19%, false 57%, 0.63 mm (n=1460) | caught 54%, false 40%, 0.56 mm (n=700) | caught 90%, false 53%, 0.69 mm (n=1580) | caught 51%, false 45%, 0.67 mm (n=1520) |
| 49-72 h | caught 10%, false 80%, 0.18 mm (n=980) | caught 25%, false 82%, 0.29 mm (n=460) | caught 82%, false 78%, 0.28 mm (n=1205) | caught 28%, false 78%, 0.20 mm (n=1135) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.2, n=920) | 1.68 (-0.2, n=492) | 1.75 (-1.0, n=1040) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
