# Forecast check

Updated 2026-12-31T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.20 (-0.1, n=10655) | 1.19 (+0.2, n=5399) | 2.42 (-1.8, n=11309) | 1.61 (-1.2, n=10909) |
| 0-24 h | 2.11 (-0.2, n=3902) | 1.13 (+0.1, n=1971) | 2.28 (-1.7, n=3967) | 1.33 (-0.9, n=3858) |
| 25-48 h | 2.21 (-0.1, n=3559) | 1.17 (+0.2, n=1800) | 2.44 (-1.8, n=3645) | 1.45 (-1.0, n=3515) |
| 49-72 h | 2.29 (+0.0, n=3194) | 1.28 (+0.3, n=1628) | 2.55 (-1.9, n=3697) | 2.07 (-1.5, n=3536) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.31 (+2.3, n=2982) | 0.97 (+0.6, n=1512) | 1.64 (-1.6, n=3162) | 1.51 (-1.2, n=3057) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.38 (-2.4, n=404) | 2.35 (+0.1, n=381) |
| Makarska | 3.21 (-3.2, n=2982) | 1.36 (+0.0, n=1512) | 4.50 (-4.5, n=3162) | 2.12 (-2.0, n=3057) |
| Hvar | 1.14 (-0.1, n=2969) | 1.03 (+0.1, n=1505) | 1.23 (-0.5, n=3148) | 1.31 (-0.9, n=3043) |
| Komiža | 1.99 (+1.5, n=1345) | 1.31 (-0.0, n=678) | 1.90 (+0.8, n=1433) | 1.14 (-0.0, n=1371) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 53%, 0.08 mm (n=5697) | caught 61%, false 48%, 0.10 mm (n=2818) | caught 90%, false 68%, 0.11 mm (n=6020) | caught 52%, false 58%, 0.09 mm (n=5971) |
| 0-24 h | caught 36%, false 44%, 0.14 mm (n=2068) | caught 63%, false 36%, 0.13 mm (n=1022) | caught 91%, false 63%, 0.17 mm (n=2102) | caught 59%, false 48%, 0.13 mm (n=2092) |
| 25-48 h | caught 10%, false 74%, 0.07 mm (n=1882) | caught 61%, false 56%, 0.11 mm (n=932) | caught 93%, false 64%, 0.12 mm (n=1924) | caught 51%, false 57%, 0.09 mm (n=1903) |
| 49-72 h | caught 11%, false 80%, 0.01 mm (n=1747) | caught 33%, false 82%, 0.04 mm (n=864) | caught 72%, false 87%, 0.05 mm (n=1994) | caught 12%, false 95%, 0.03 mm (n=1976) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 40%, 0.20 mm (n=14580) | caught 44%, false 39%, 0.19 mm (n=7200) | caught 77%, false 55%, 0.21 mm (n=15435) | caught 46%, false 44%, 0.20 mm (n=15285) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5340) | caught 47%, false 27%, 0.30 mm (n=2640) | caught 81%, false 44%, 0.30 mm (n=5430) | caught 51%, false 32%, 0.31 mm (n=5400) |
| 25-48 h | caught 17%, false 56%, 0.19 mm (n=4860) | caught 45%, false 44%, 0.17 mm (n=2400) | caught 80%, false 55%, 0.23 mm (n=4980) | caught 46%, false 47%, 0.21 mm (n=4920) |
| 49-72 h | caught 8%, false 79%, 0.05 mm (n=4380) | caught 15%, false 83%, 0.07 mm (n=2160) | caught 52%, false 82%, 0.08 mm (n=5025) | caught 22%, false 80%, 0.05 mm (n=4965) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2790) | 1.77 (-0.9, n=1512) | 1.78 (-1.2, n=3162) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
