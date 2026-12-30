# Forecast check

Updated 2026-12-30T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.24 (-0.1, n=9779) | 1.21 (+0.2, n=4961) | 2.46 (-1.8, n=10409) | 1.65 (-1.2, n=9992) |
| 0-24 h | 2.14 (-0.1, n=3610) | 1.15 (+0.1, n=1825) | 2.30 (-1.7, n=3683) | 1.35 (-1.0, n=3566) |
| 25-48 h | 2.25 (-0.1, n=3267) | 1.19 (+0.2, n=1654) | 2.47 (-1.8, n=3353) | 1.49 (-1.0, n=3223) |
| 49-72 h | 2.34 (+0.1, n=2902) | 1.32 (+0.4, n=1482) | 2.62 (-2.0, n=3373) | 2.13 (-1.6, n=3203) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.36 (+2.3, n=2730) | 0.94 (+0.6, n=1386) | 1.69 (-1.6, n=2904) | 1.60 (-1.4, n=2793) |
| Sinj | 2.53 (-0.4, n=341) | 2.46 (+0.2, n=174) | 3.49 (-2.5, n=367) | 2.45 (+0.1, n=344) |
| Makarska | 3.21 (-3.2, n=2730) | 1.39 (+0.1, n=1386) | 4.51 (-4.5, n=2904) | 2.11 (-2.0, n=2793) |
| Hvar | 1.20 (-0.1, n=2729) | 1.09 (+0.1, n=1385) | 1.28 (-0.5, n=2902) | 1.36 (-0.9, n=2792) |
| Komiža | 2.04 (+1.6, n=1249) | 1.34 (+0.0, n=630) | 1.94 (+0.8, n=1332) | 1.15 (-0.1, n=1270) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5193) | caught 61%, false 42%, 0.10 mm (n=2566) | caught 90%, false 64%, 0.12 mm (n=5504) | caught 52%, false 55%, 0.09 mm (n=5443) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1900) | caught 63%, false 33%, 0.14 mm (n=938) | caught 91%, false 62%, 0.18 mm (n=1940) | caught 59%, false 48%, 0.15 mm (n=1924) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1714) | caught 61%, false 50%, 0.12 mm (n=848) | caught 93%, false 61%, 0.12 mm (n=1756) | caught 51%, false 56%, 0.10 mm (n=1735) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1579) | caught 33%, false 70%, 0.04 mm (n=780) | caught 72%, false 82%, 0.05 mm (n=1808) | caught 12%, false 92%, 0.03 mm (n=1784) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13320) | caught 44%, false 35%, 0.20 mm (n=6570) | caught 78%, false 52%, 0.22 mm (n=14145) | caught 45%, false 41%, 0.21 mm (n=13965) |
| 0-24 h | caught 38%, false 29%, 0.36 mm (n=4920) | caught 48%, false 26%, 0.32 mm (n=2430) | caught 81%, false 43%, 0.33 mm (n=5025) | caught 50%, false 31%, 0.34 mm (n=4980) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4440) | caught 45%, false 40%, 0.18 mm (n=2190) | caught 81%, false 53%, 0.25 mm (n=4560) | caught 45%, false 46%, 0.23 mm (n=4500) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3960) | caught 12%, false 82%, 0.07 mm (n=1950) | caught 52%, false 79%, 0.08 mm (n=4560) | caught 16%, false 79%, 0.06 mm (n=4485) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2559) | 1.77 (-1.0, n=1386) | 1.76 (-1.2, n=2904) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
