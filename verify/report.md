# Forecast check

Updated 2026-12-28T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.07 (-0.1, n=7460) | 1.14 (+0.1, n=3791) | 2.48 (-2.0, n=7972) | 1.62 (-1.2, n=7557) |
| 0-24 h | 1.95 (-0.2, n=2830) | 1.06 (-0.0, n=1435) | 2.26 (-1.8, n=2906) | 1.33 (-1.0, n=2786) |
| 25-48 h | 2.10 (-0.2, n=2487) | 1.12 (+0.1, n=1264) | 2.51 (-2.0, n=2573) | 1.46 (-1.0, n=2443) |
| 49-72 h | 2.19 (+0.0, n=2143) | 1.28 (+0.3, n=1092) | 2.70 (-2.2, n=2493) | 2.15 (-1.7, n=2328) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=2088) | 0.95 (+0.7, n=1062) | 1.62 (-1.6, n=2229) | 1.59 (-1.3, n=2118) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.54 (-3.5, n=279) | 2.01 (-0.7, n=257) |
| Makarska | 3.02 (-3.0, n=2088) | 1.29 (-0.2, n=1062) | 4.87 (-4.9, n=2229) | 2.16 (-2.1, n=2118) |
| Hvar | 1.05 (-0.1, n=2087) | 1.02 (-0.1, n=1061) | 1.13 (-0.6, n=2227) | 1.29 (-0.8, n=2117) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1008) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3897) | caught 61%, false 42%, 0.14 mm (n=1918) | caught 90%, false 64%, 0.16 mm (n=4154) | caught 52%, false 55%, 0.13 mm (n=4093) |
| 0-24 h | caught 36%, false 44%, 0.20 mm (n=1468) | caught 63%, false 33%, 0.18 mm (n=722) | caught 91%, false 62%, 0.23 mm (n=1508) | caught 59%, false 48%, 0.19 mm (n=1492) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1282) | caught 61%, false 50%, 0.16 mm (n=632) | caught 93%, false 61%, 0.16 mm (n=1324) | caught 51%, false 56%, 0.14 mm (n=1303) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1147) | caught 33%, false 70%, 0.06 mm (n=564) | caught 72%, false 82%, 0.06 mm (n=1322) | caught 12%, false 92%, 0.04 mm (n=1298) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.29 mm (n=10080) | caught 44%, false 35%, 0.27 mm (n=4950) | caught 78%, false 52%, 0.29 mm (n=10770) | caught 45%, false 41%, 0.28 mm (n=10590) |
| 0-24 h | caught 38%, false 29%, 0.47 mm (n=3840) | caught 48%, false 26%, 0.42 mm (n=1890) | caught 81%, false 43%, 0.41 mm (n=3945) | caught 50%, false 31%, 0.43 mm (n=3900) |
| 25-48 h | caught 17%, false 57%, 0.28 mm (n=3360) | caught 45%, false 40%, 0.24 mm (n=1650) | caught 81%, false 53%, 0.32 mm (n=3480) | caught 45%, false 46%, 0.31 mm (n=3420) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2880) | caught 12%, false 82%, 0.10 mm (n=1410) | caught 52%, false 79%, 0.11 mm (n=3345) | caught 16%, false 79%, 0.08 mm (n=3270) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.01 (-0.9, n=1965) | 1.86 (-1.0, n=1062) | 1.91 (-1.3, n=2229) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
