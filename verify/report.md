# Forecast check

Updated 2026-12-31T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.15 (-0.1, n=10998) | 1.18 (+0.2, n=5573) | 2.39 (-1.8, n=11660) | 1.58 (-1.1, n=11269) |
| 0-24 h | 2.07 (-0.1, n=4013) | 1.12 (+0.1, n=2029) | 2.26 (-1.7, n=4069) | 1.31 (-0.9, n=3974) |
| 25-48 h | 2.17 (-0.1, n=3675) | 1.16 (+0.2, n=1858) | 2.40 (-1.8, n=3761) | 1.42 (-1.0, n=3631) |
| 49-72 h | 2.24 (+0.1, n=3310) | 1.27 (+0.3, n=1686) | 2.52 (-1.9, n=3830) | 2.04 (-1.5, n=3664) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.29 (+2.3, n=3065) | 0.98 (+0.7, n=1554) | 1.62 (-1.5, n=3248) | 1.49 (-1.2, n=3144) |
| Sinj | 2.40 (-0.5, n=388) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=416) | 2.31 (+0.0, n=393) |
| Makarska | 3.14 (-3.1, n=3065) | 1.36 (-0.0, n=1554) | 4.48 (-4.5, n=3248) | 2.11 (-2.0, n=3144) |
| Hvar | 1.11 (-0.1, n=3052) | 1.02 (+0.0, n=1547) | 1.22 (-0.5, n=3234) | 1.28 (-0.8, n=3130) |
| Komiža | 1.90 (+1.5, n=1428) | 1.29 (-0.1, n=720) | 1.81 (+0.7, n=1514) | 1.10 (-0.0, n=1458) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 59%, 0.08 mm (n=5863) | caught 61%, false 48%, 0.09 mm (n=2902) | caught 90%, false 73%, 0.12 mm (n=6192) | caught 52%, false 59%, 0.09 mm (n=6145) |
| 0-24 h | caught 36%, false 47%, 0.14 mm (n=2122) | caught 63%, false 36%, 0.12 mm (n=1050) | caught 91%, false 66%, 0.17 mm (n=2154) | caught 59%, false 48%, 0.13 mm (n=2148) |
| 25-48 h | caught 10%, false 78%, 0.07 mm (n=1938) | caught 61%, false 56%, 0.11 mm (n=960) | caught 93%, false 70%, 0.13 mm (n=1980) | caught 51%, false 57%, 0.09 mm (n=1959) |
| 49-72 h | caught 11%, false 90%, 0.02 mm (n=1803) | caught 33%, false 83%, 0.04 mm (n=892) | caught 72%, false 91%, 0.06 mm (n=2058) | caught 12%, false 96%, 0.03 mm (n=2038) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 44%, 0.20 mm (n=14995) | caught 38%, false 39%, 0.18 mm (n=7410) | caught 74%, false 58%, 0.21 mm (n=15865) | caught 41%, false 48%, 0.20 mm (n=15720) |
| 0-24 h | caught 36%, false 31%, 0.33 mm (n=5475) | caught 44%, false 27%, 0.29 mm (n=2710) | caught 79%, false 46%, 0.30 mm (n=5560) | caught 48%, false 35%, 0.31 mm (n=5540) |
| 25-48 h | caught 15%, false 62%, 0.19 mm (n=5000) | caught 39%, false 44%, 0.17 mm (n=2470) | caught 76%, false 57%, 0.23 mm (n=5120) | caught 41%, false 51%, 0.21 mm (n=5060) |
| 49-72 h | caught 8%, false 80%, 0.05 mm (n=4520) | caught 10%, false 84%, 0.07 mm (n=2230) | caught 49%, false 82%, 0.09 mm (n=5185) | caught 18%, false 81%, 0.06 mm (n=5120) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2866) | 1.78 (-0.9, n=1554) | 1.81 (-1.3, n=3248) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
