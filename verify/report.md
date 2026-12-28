# Forecast check

Updated 2026-12-28T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.04 (-0.1, n=8276) | 1.15 (+0.1, n=4199) | 2.49 (-2.0, n=8820) | 1.62 (-1.2, n=8406) |
| 0-24 h | 1.94 (-0.1, n=3102) | 1.07 (-0.0, n=1571) | 2.27 (-1.8, n=3175) | 1.33 (-1.0, n=3058) |
| 25-48 h | 2.06 (-0.1, n=2759) | 1.13 (+0.1, n=1400) | 2.53 (-2.0, n=2845) | 1.45 (-1.0, n=2715) |
| 49-72 h | 2.13 (+0.1, n=2415) | 1.27 (+0.2, n=1228) | 2.71 (-2.2, n=2800) | 2.14 (-1.6, n=2633) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.13 (+2.1, n=2304) | 0.93 (+0.6, n=1170) | 1.68 (-1.6, n=2454) | 1.66 (-1.4, n=2343) |
| Sinj | 2.14 (-1.0, n=294) | 1.88 (-0.5, n=150) | 3.43 (-3.3, n=316) | 1.99 (-0.6, n=294) |
| Makarska | 2.90 (-2.9, n=2304) | 1.28 (-0.2, n=1170) | 4.77 (-4.8, n=2454) | 2.07 (-2.0, n=2343) |
| Hvar | 1.07 (-0.1, n=2303) | 1.04 (-0.1, n=1169) | 1.19 (-0.6, n=2452) | 1.28 (-0.8, n=2342) |
| Komiža | 2.03 (+1.5, n=1071) | 1.35 (+0.0, n=540) | 1.90 (+0.8, n=1144) | 1.18 (+0.0, n=1084) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.11 mm (n=4329) | caught 61%, false 42%, 0.12 mm (n=2134) | caught 90%, false 64%, 0.14 mm (n=4604) | caught 52%, false 55%, 0.11 mm (n=4543) |
| 0-24 h | caught 36%, false 44%, 0.18 mm (n=1612) | caught 63%, false 33%, 0.16 mm (n=794) | caught 91%, false 62%, 0.21 mm (n=1652) | caught 59%, false 48%, 0.17 mm (n=1636) |
| 25-48 h | caught 10%, false 73%, 0.10 mm (n=1426) | caught 61%, false 50%, 0.15 mm (n=704) | caught 93%, false 61%, 0.15 mm (n=1468) | caught 51%, false 56%, 0.12 mm (n=1447) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1291) | caught 33%, false 70%, 0.05 mm (n=636) | caught 72%, false 82%, 0.06 mm (n=1484) | caught 12%, false 92%, 0.04 mm (n=1460) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.26 mm (n=11160) | caught 44%, false 35%, 0.24 mm (n=5490) | caught 78%, false 52%, 0.26 mm (n=11895) | caught 45%, false 41%, 0.26 mm (n=11715) |
| 0-24 h | caught 38%, false 29%, 0.43 mm (n=4200) | caught 48%, false 26%, 0.38 mm (n=2070) | caught 81%, false 43%, 0.38 mm (n=4305) | caught 50%, false 31%, 0.40 mm (n=4260) |
| 25-48 h | caught 17%, false 57%, 0.25 mm (n=3720) | caught 45%, false 40%, 0.22 mm (n=1830) | caught 81%, false 53%, 0.29 mm (n=3840) | caught 45%, false 46%, 0.28 mm (n=3780) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3240) | caught 12%, false 82%, 0.09 mm (n=1590) | caught 52%, false 79%, 0.10 mm (n=3750) | caught 16%, false 79%, 0.07 mm (n=3675) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.01 (-1.0, n=2163) | 1.88 (-1.1, n=1170) | 1.90 (-1.3, n=2454) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
