# Forecast check

Updated 2026-12-29T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.14 (-0.0, n=9296) | 1.20 (+0.2, n=4715) | 2.47 (-1.8, n=9896) | 1.60 (-1.2, n=9480) |
| 0-24 h | 2.05 (-0.1, n=3446) | 1.12 (+0.0, n=1743) | 2.29 (-1.7, n=3519) | 1.32 (-0.9, n=3402) |
| 25-48 h | 2.15 (-0.1, n=3103) | 1.18 (+0.2, n=1572) | 2.49 (-1.9, n=3189) | 1.44 (-1.0, n=3059) |
| 49-72 h | 2.24 (+0.1, n=2747) | 1.31 (+0.3, n=1400) | 2.66 (-2.0, n=3188) | 2.09 (-1.6, n=3019) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.26 (+2.2, n=2589) | 0.94 (+0.6, n=1314) | 1.69 (-1.6, n=2754) | 1.61 (-1.4, n=2643) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=354) | 2.25 (-0.2, n=331) |
| Makarska | 3.03 (-3.0, n=2589) | 1.32 (-0.0, n=1314) | 4.58 (-4.6, n=2754) | 2.07 (-2.0, n=2643) |
| Hvar | 1.12 (+0.0, n=2588) | 1.11 (+0.1, n=1313) | 1.26 (-0.5, n=2752) | 1.25 (-0.7, n=2642) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1282) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4905) | caught 61%, false 42%, 0.11 mm (n=2422) | caught 90%, false 64%, 0.13 mm (n=5204) | caught 52%, false 55%, 0.10 mm (n=5143) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1804) | caught 63%, false 33%, 0.14 mm (n=890) | caught 91%, false 62%, 0.19 mm (n=1844) | caught 59%, false 48%, 0.15 mm (n=1828) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1618) | caught 61%, false 50%, 0.13 mm (n=800) | caught 93%, false 61%, 0.13 mm (n=1660) | caught 51%, false 56%, 0.11 mm (n=1639) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1483) | caught 33%, false 70%, 0.04 mm (n=732) | caught 72%, false 82%, 0.05 mm (n=1700) | caught 12%, false 92%, 0.03 mm (n=1676) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12600) | caught 44%, false 35%, 0.22 mm (n=6210) | caught 78%, false 52%, 0.23 mm (n=13395) | caught 45%, false 41%, 0.23 mm (n=13215) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4680) | caught 48%, false 26%, 0.34 mm (n=2310) | caught 81%, false 43%, 0.34 mm (n=4785) | caught 50%, false 31%, 0.36 mm (n=4740) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4200) | caught 45%, false 40%, 0.19 mm (n=2070) | caught 81%, false 53%, 0.26 mm (n=4320) | caught 45%, false 46%, 0.25 mm (n=4260) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3720) | caught 12%, false 82%, 0.08 mm (n=1830) | caught 52%, false 79%, 0.09 mm (n=4290) | caught 16%, false 79%, 0.06 mm (n=4215) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.9, n=2427) | 1.80 (-1.0, n=1314) | 1.79 (-1.3, n=2754) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
