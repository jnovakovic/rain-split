# Forecast check

Updated 2026-12-24T02:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=3257) | 1.11 (+0.4, n=1688) | 1.91 (-1.4, n=3572) | 1.41 (-1.0, n=3189) |
| 0-24 h | 1.65 (-0.2, n=1427) | 0.98 (+0.1, n=732) | 1.73 (-1.3, n=1488) | 1.20 (-0.9, n=1386) |
| 25-48 h | 1.98 (-0.4, n=1087) | 1.04 (+0.3, n=564) | 1.94 (-1.5, n=1173) | 1.43 (-1.1, n=1043) |
| 49-72 h | 2.20 (-0.1, n=743) | 1.46 (+0.9, n=392) | 2.14 (-1.5, n=911) | 1.77 (-1.1, n=760) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=911) | 1.27 (+1.3, n=473) | 0.85 (-0.8, n=998) | 1.07 (-0.6, n=894) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=126) | 1.47 (-0.7, n=109) |
| Makarska | 2.79 (-2.8, n=911) | 1.13 (+0.0, n=473) | 3.87 (-3.9, n=998) | 1.90 (-1.9, n=894) |
| Hvar | 0.96 (-0.4, n=910) | 0.82 (+0.0, n=472) | 0.92 (-0.5, n=996) | 1.31 (-1.0, n=893) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.87 (+1.0, n=454) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.30 mm (n=1543) | caught 61%, false 40%, 0.35 mm (n=740) | caught 90%, false 64%, 0.38 mm (n=1692) | caught 52%, false 55%, 0.31 mm (n=1645) |
| 0-24 h | caught 36%, false 44%, 0.43 mm (n=682) | caught 63%, false 30%, 0.39 mm (n=328) | caught 91%, false 61%, 0.49 mm (n=714) | caught 59%, false 48%, 0.40 mm (n=708) |
| 25-48 h | caught 10%, false 72%, 0.28 mm (n=498) | caught 61%, false 50%, 0.43 mm (n=240) | caught 93%, false 60%, 0.40 mm (n=540) | caught 51%, false 56%, 0.35 mm (n=519) |
| 49-72 h | caught 11%, false 60%, 0.07 mm (n=363) | caught 33%, false 70%, 0.19 mm (n=172) | caught 72%, false 82%, 0.19 mm (n=438) | caught 12%, false 91%, 0.12 mm (n=418) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.68 mm (n=4195) | caught 50%, false 35%, 0.65 mm (n=2005) | caught 87%, false 52%, 0.66 mm (n=4615) | caught 51%, false 40%, 0.65 mm (n=4470) |
| 0-24 h | caught 41%, false 29%, 0.94 mm (n=1875) | caught 51%, false 25%, 0.86 mm (n=905) | caught 85%, false 42%, 0.82 mm (n=1960) | caught 54%, false 30%, 0.86 mm (n=1940) |
| 25-48 h | caught 19%, false 57%, 0.66 mm (n=1400) | caught 54%, false 40%, 0.58 mm (n=670) | caught 90%, false 53%, 0.72 mm (n=1520) | caught 51%, false 45%, 0.70 mm (n=1460) |
| 49-72 h | caught 10%, false 80%, 0.20 mm (n=920) | caught 25%, false 82%, 0.31 mm (n=430) | caught 82%, false 78%, 0.30 mm (n=1135) | caught 28%, false 78%, 0.21 mm (n=1070) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.85 (-0.1, n=886) | 1.67 (-0.2, n=473) | 1.74 (-0.9, n=998) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
