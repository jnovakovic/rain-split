# Forecast check

Updated 2026-12-31T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.17 (-0.1, n=10895) | 1.18 (+0.2, n=5519) | 2.40 (-1.8, n=11561) | 1.59 (-1.1, n=11157) |
| 0-24 h | 2.08 (-0.1, n=3982) | 1.13 (+0.1, n=2011) | 2.26 (-1.7, n=4047) | 1.31 (-0.9, n=3938) |
| 25-48 h | 2.18 (-0.1, n=3639) | 1.16 (+0.2, n=1840) | 2.42 (-1.8, n=3725) | 1.43 (-1.0, n=3595) |
| 49-72 h | 2.26 (+0.1, n=3274) | 1.27 (+0.3, n=1668) | 2.53 (-1.9, n=3789) | 2.05 (-1.5, n=3624) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.30 (+2.3, n=3042) | 0.97 (+0.7, n=1542) | 1.62 (-1.5, n=3226) | 1.49 (-1.2, n=3119) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.37 (-2.4, n=405) | 2.35 (+0.1, n=381) |
| Makarska | 3.16 (-3.1, n=3042) | 1.36 (-0.0, n=1542) | 4.49 (-4.5, n=3226) | 2.11 (-2.0, n=3119) |
| Hvar | 1.12 (-0.1, n=3029) | 1.02 (+0.0, n=1535) | 1.22 (-0.5, n=3212) | 1.29 (-0.9, n=3105) |
| Komiža | 1.92 (+1.5, n=1405) | 1.30 (-0.0, n=708) | 1.83 (+0.8, n=1492) | 1.11 (-0.0, n=1433) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 57%, 0.08 mm (n=5817) | caught 61%, false 48%, 0.09 mm (n=2878) | caught 90%, false 72%, 0.12 mm (n=6148) | caught 52%, false 59%, 0.09 mm (n=6095) |
| 0-24 h | caught 36%, false 45%, 0.14 mm (n=2108) | caught 63%, false 36%, 0.12 mm (n=1042) | caught 91%, false 66%, 0.17 mm (n=2144) | caught 59%, false 48%, 0.13 mm (n=2132) |
| 25-48 h | caught 10%, false 78%, 0.07 mm (n=1922) | caught 61%, false 56%, 0.11 mm (n=952) | caught 93%, false 68%, 0.12 mm (n=1964) | caught 51%, false 57%, 0.09 mm (n=1943) |
| 49-72 h | caught 11%, false 88%, 0.02 mm (n=1787) | caught 33%, false 83%, 0.04 mm (n=884) | caught 72%, false 90%, 0.06 mm (n=2040) | caught 12%, false 95%, 0.03 mm (n=2020) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 43%, 0.20 mm (n=14880) | caught 41%, false 39%, 0.18 mm (n=7350) | caught 75%, false 58%, 0.21 mm (n=15755) | caught 43%, false 47%, 0.20 mm (n=15595) |
| 0-24 h | caught 36%, false 31%, 0.33 mm (n=5440) | caught 45%, false 27%, 0.30 mm (n=2690) | caught 79%, false 46%, 0.30 mm (n=5535) | caught 49%, false 34%, 0.31 mm (n=5500) |
| 25-48 h | caught 16%, false 60%, 0.19 mm (n=4960) | caught 41%, false 44%, 0.17 mm (n=2450) | caught 77%, false 58%, 0.23 mm (n=5080) | caught 43%, false 50%, 0.21 mm (n=5020) |
| 49-72 h | caught 6%, false 85%, 0.05 mm (n=4480) | caught 12%, false 84%, 0.07 mm (n=2210) | caught 48%, false 83%, 0.09 mm (n=5140) | caught 20%, false 82%, 0.06 mm (n=5075) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2845) | 1.77 (-0.9, n=1542) | 1.80 (-1.2, n=3226) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
