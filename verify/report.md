# Forecast check

Updated 2026-12-28T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=7316) | 1.14 (+0.1, n=3719) | 2.46 (-2.0, n=7810) | 1.61 (-1.2, n=7410) |
| 0-24 h | 1.96 (-0.2, n=2782) | 1.06 (-0.0, n=1411) | 2.24 (-1.8, n=2849) | 1.32 (-1.0, n=2738) |
| 25-48 h | 2.12 (-0.2, n=2439) | 1.12 (+0.1, n=1240) | 2.49 (-2.0, n=2525) | 1.45 (-1.0, n=2395) |
| 49-72 h | 2.22 (+0.0, n=2095) | 1.28 (+0.3, n=1068) | 2.69 (-2.2, n=2436) | 2.13 (-1.6, n=2277) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=2040) | 0.96 (+0.7, n=1038) | 1.59 (-1.6, n=2176) | 1.54 (-1.3, n=2069) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.53 (-3.5, n=278) | 2.01 (-0.7, n=257) |
| Makarska | 3.08 (-3.1, n=2040) | 1.27 (-0.3, n=1038) | 4.87 (-4.9, n=2176) | 2.17 (-2.1, n=2069) |
| Hvar | 1.06 (-0.1, n=2039) | 1.03 (-0.0, n=1037) | 1.11 (-0.6, n=2174) | 1.28 (-0.8, n=2068) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1006) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3801) | caught 61%, false 42%, 0.14 mm (n=1870) | caught 90%, false 64%, 0.16 mm (n=4048) | caught 52%, false 55%, 0.13 mm (n=3995) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1436) | caught 63%, false 33%, 0.18 mm (n=706) | caught 91%, false 62%, 0.24 mm (n=1472) | caught 59%, false 48%, 0.19 mm (n=1460) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1250) | caught 61%, false 50%, 0.17 mm (n=616) | caught 93%, false 61%, 0.17 mm (n=1292) | caught 51%, false 56%, 0.14 mm (n=1271) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1115) | caught 33%, false 70%, 0.06 mm (n=548) | caught 72%, false 82%, 0.07 mm (n=1284) | caught 12%, false 92%, 0.04 mm (n=1264) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.30 mm (n=9840) | caught 44%, false 35%, 0.28 mm (n=4830) | caught 78%, false 52%, 0.30 mm (n=10505) | caught 45%, false 41%, 0.29 mm (n=10345) |
| 0-24 h | caught 38%, false 29%, 0.48 mm (n=3760) | caught 48%, false 26%, 0.43 mm (n=1850) | caught 81%, false 43%, 0.42 mm (n=3855) | caught 50%, false 31%, 0.44 mm (n=3820) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3280) | caught 45%, false 40%, 0.25 mm (n=1610) | caught 81%, false 53%, 0.33 mm (n=3400) | caught 45%, false 46%, 0.31 mm (n=3340) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2800) | caught 12%, false 82%, 0.11 mm (n=1370) | caught 52%, false 79%, 0.11 mm (n=3250) | caught 16%, false 79%, 0.08 mm (n=3185) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.9, n=1921) | 1.84 (-0.9, n=1038) | 1.91 (-1.3, n=2176) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
