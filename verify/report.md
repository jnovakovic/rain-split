# Forecast check

Updated 2026-12-31T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.13 (-0.1, n=11195) | 1.18 (+0.2, n=5669) | 2.38 (-1.8, n=11871) | 1.58 (-1.1, n=11471) |
| 0-24 h | 2.05 (-0.1, n=4082) | 1.12 (+0.1, n=2061) | 2.25 (-1.7, n=4146) | 1.30 (-0.9, n=4038) |
| 25-48 h | 2.14 (-0.1, n=3739) | 1.16 (+0.2, n=1890) | 2.39 (-1.8, n=3825) | 1.42 (-1.0, n=3695) |
| 49-72 h | 2.22 (+0.0, n=3374) | 1.26 (+0.3, n=1718) | 2.50 (-1.9, n=3900) | 2.04 (-1.5, n=3738) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.27 (+2.3, n=3126) | 0.98 (+0.7, n=1584) | 1.60 (-1.5, n=3312) | 1.48 (-1.2, n=3207) |
| Sinj | 2.40 (-0.5, n=389) | 2.22 (+0.2, n=198) | 3.36 (-2.4, n=417) | 2.31 (+0.0, n=393) |
| Makarska | 3.11 (-3.1, n=3126) | 1.36 (-0.0, n=1584) | 4.47 (-4.5, n=3312) | 2.12 (-2.0, n=3207) |
| Hvar | 1.09 (-0.1, n=3113) | 1.01 (+0.0, n=1577) | 1.20 (-0.5, n=3298) | 1.27 (-0.8, n=3193) |
| Komiža | 1.88 (+1.4, n=1441) | 1.29 (-0.1, n=726) | 1.79 (+0.7, n=1532) | 1.09 (-0.0, n=1471) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 62%, 0.08 mm (n=5985) | caught 61%, false 49%, 0.09 mm (n=2962) | caught 90%, false 75%, 0.13 mm (n=6320) | caught 51%, false 63%, 0.09 mm (n=6271) |
| 0-24 h | caught 37%, false 48%, 0.14 mm (n=2164) | caught 63%, false 35%, 0.12 mm (n=1070) | caught 91%, false 69%, 0.18 mm (n=2198) | caught 57%, false 50%, 0.13 mm (n=2188) |
| 25-48 h | caught 11%, false 80%, 0.07 mm (n=1978) | caught 63%, false 56%, 0.11 mm (n=980) | caught 93%, false 72%, 0.13 mm (n=2020) | caught 49%, false 61%, 0.09 mm (n=1999) |
| 49-72 h | caught 17%, false 88%, 0.02 mm (n=1843) | caught 36%, false 82%, 0.04 mm (n=912) | caught 76%, false 90%, 0.07 mm (n=2102) | caught 14%, false 95%, 0.03 mm (n=2084) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 45%, 0.20 mm (n=15300) | caught 37%, false 41%, 0.18 mm (n=7560) | caught 74%, false 59%, 0.21 mm (n=16185) | caught 42%, false 49%, 0.20 mm (n=16035) |
| 0-24 h | caught 36%, false 32%, 0.33 mm (n=5580) | caught 43%, false 27%, 0.29 mm (n=2760) | caught 78%, false 48%, 0.30 mm (n=5670) | caught 48%, false 36%, 0.31 mm (n=5640) |
| 25-48 h | caught 18%, false 60%, 0.19 mm (n=5100) | caught 37%, false 46%, 0.16 mm (n=2520) | caught 77%, false 58%, 0.23 mm (n=5220) | caught 42%, false 52%, 0.21 mm (n=5160) |
| 49-72 h | caught 14%, false 71%, 0.05 mm (n=4620) | caught 9%, false 85%, 0.07 mm (n=2280) | caught 53%, false 81%, 0.09 mm (n=5295) | caught 24%, false 78%, 0.06 mm (n=5235) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2922) | 1.81 (-0.9, n=1584) | 1.84 (-1.3, n=3312) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
