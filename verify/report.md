# Forecast check

Updated 2026-12-26T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=5948) | 1.09 (-0.0, n=3035) | 2.37 (-2.0, n=6393) | 1.63 (-1.3, n=5984) |
| 0-24 h | 1.80 (-0.3, n=2326) | 1.00 (-0.2, n=1183) | 2.14 (-1.8, n=2400) | 1.34 (-1.1, n=2282) |
| 25-48 h | 2.03 (-0.5, n=1983) | 1.05 (-0.1, n=1012) | 2.40 (-2.0, n=2069) | 1.52 (-1.2, n=1939) |
| 49-72 h | 2.12 (-0.2, n=1639) | 1.26 (+0.1, n=840) | 2.62 (-2.1, n=1924) | 2.15 (-1.7, n=1763) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1656) | 0.98 (+0.8, n=846) | 1.40 (-1.4, n=1779) | 1.58 (-1.3, n=1668) |
| Sinj | 1.89 (-1.2, n=210) | 1.53 (-0.7, n=108) | 3.25 (-3.2, n=227) | 1.67 (-0.8, n=208) |
| Makarska | 3.15 (-3.1, n=1656) | 1.16 (-0.5, n=846) | 4.80 (-4.8, n=1779) | 2.26 (-2.2, n=1668) |
| Hvar | 0.99 (-0.3, n=1655) | 0.96 (-0.3, n=845) | 1.10 (-0.8, n=1777) | 1.30 (-0.9, n=1667) |
| Komiža | 1.74 (+1.2, n=771) | 1.33 (-0.2, n=390) | 1.70 (+0.7, n=831) | 1.10 (-0.1, n=773) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3033) | caught 61%, false 42%, 0.18 mm (n=1486) | caught 90%, false 64%, 0.20 mm (n=3254) | caught 52%, false 55%, 0.16 mm (n=3193) |
| 0-24 h | caught 36%, false 44%, 0.25 mm (n=1180) | caught 63%, false 33%, 0.22 mm (n=578) | caught 91%, false 62%, 0.29 mm (n=1220) | caught 59%, false 48%, 0.23 mm (n=1204) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=994) | caught 61%, false 50%, 0.21 mm (n=488) | caught 93%, false 61%, 0.21 mm (n=1036) | caught 51%, false 56%, 0.18 mm (n=1015) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=859) | caught 33%, false 70%, 0.08 mm (n=420) | caught 72%, false 82%, 0.09 mm (n=998) | caught 12%, false 92%, 0.05 mm (n=974) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.37 mm (n=7920) | caught 45%, false 35%, 0.34 mm (n=3870) | caught 79%, false 52%, 0.37 mm (n=8520) | caught 46%, false 41%, 0.36 mm (n=8340) |
| 0-24 h | caught 39%, false 29%, 0.57 mm (n=3120) | caught 48%, false 26%, 0.52 mm (n=1530) | caught 82%, false 43%, 0.51 mm (n=3225) | caught 51%, false 31%, 0.53 mm (n=3180) |
| 25-48 h | caught 17%, false 57%, 0.36 mm (n=2640) | caught 46%, false 40%, 0.31 mm (n=1290) | caught 83%, false 53%, 0.41 mm (n=2760) | caught 46%, false 46%, 0.39 mm (n=2700) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2160) | caught 14%, false 82%, 0.14 mm (n=1050) | caught 56%, false 79%, 0.15 mm (n=2535) | caught 17%, false 79%, 0.11 mm (n=2460) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.14 (-0.9, n=1569) | 1.92 (-0.8, n=846) | 2.14 (-1.5, n=1779) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
