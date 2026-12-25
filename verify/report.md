# Forecast check

Updated 2026-12-25T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4868) | 1.08 (+0.1, n=2495) | 2.22 (-1.8, n=5269) | 1.54 (-1.2, n=4862) |
| 0-24 h | 1.75 (-0.3, n=1966) | 0.99 (-0.0, n=1003) | 2.01 (-1.6, n=2044) | 1.26 (-1.0, n=1922) |
| 25-48 h | 2.00 (-0.5, n=1623) | 1.04 (+0.1, n=832) | 2.26 (-1.8, n=1709) | 1.46 (-1.1, n=1579) |
| 49-72 h | 2.13 (-0.2, n=1279) | 1.28 (+0.4, n=660) | 2.44 (-1.9, n=1516) | 2.02 (-1.5, n=1361) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1356) | 1.05 (+1.0, n=696) | 1.20 (-1.1, n=1467) | 1.35 (-1.0, n=1356) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.00 (-3.0, n=1356) | 1.13 (-0.3, n=696) | 4.54 (-4.5, n=1467) | 2.14 (-2.1, n=1356) |
| Hvar | 0.99 (-0.3, n=1343) | 0.89 (-0.1, n=689) | 1.02 (-0.7, n=1453) | 1.27 (-0.8, n=1343) |
| Komiža | 1.75 (+1.1, n=639) | 1.32 (-0.0, n=324) | 1.69 (+0.8, n=693) | 1.11 (-0.2, n=636) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.19 mm (n=2433) | caught 61%, false 42%, 0.22 mm (n=1186) | caught 90%, false 64%, 0.25 mm (n=2630) | caught 52%, false 55%, 0.20 mm (n=2569) |
| 0-24 h | caught 36%, false 44%, 0.30 mm (n=980) | caught 63%, false 33%, 0.27 mm (n=478) | caught 91%, false 62%, 0.34 mm (n=1022) | caught 59%, false 48%, 0.28 mm (n=1004) |
| 25-48 h | caught 10%, false 73%, 0.18 mm (n=794) | caught 61%, false 50%, 0.27 mm (n=388) | caught 93%, false 61%, 0.26 mm (n=836) | caught 51%, false 56%, 0.22 mm (n=815) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=659) | caught 33%, false 70%, 0.10 mm (n=320) | caught 72%, false 82%, 0.11 mm (n=772) | caught 12%, false 92%, 0.07 mm (n=750) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.46 mm (n=6420) | caught 45%, false 35%, 0.43 mm (n=3120) | caught 79%, false 52%, 0.45 mm (n=6960) | caught 46%, false 40%, 0.44 mm (n=6780) |
| 0-24 h | caught 39%, false 29%, 0.68 mm (n=2620) | caught 48%, false 26%, 0.62 mm (n=1280) | caught 82%, false 43%, 0.60 mm (n=2730) | caught 51%, false 30%, 0.63 mm (n=2680) |
| 25-48 h | caught 17%, false 57%, 0.44 mm (n=2140) | caught 46%, false 40%, 0.39 mm (n=1040) | caught 83%, false 53%, 0.50 mm (n=2260) | caught 46%, false 45%, 0.48 mm (n=2200) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1660) | caught 14%, false 82%, 0.18 mm (n=800) | caught 56%, false 78%, 0.19 mm (n=1970) | caught 17%, false 79%, 0.14 mm (n=1900) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.5, n=1294) | 1.72 (-0.6, n=696) | 1.75 (-1.0, n=1467) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
