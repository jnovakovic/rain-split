# Forecast check

Updated 2026-12-31T09:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.19 (-0.1, n=10751) | 1.18 (+0.2, n=5447) | 2.41 (-1.8, n=11397) | 1.60 (-1.2, n=11005) |
| 0-24 h | 2.10 (-0.2, n=3934) | 1.13 (+0.1, n=1987) | 2.27 (-1.7, n=3983) | 1.32 (-0.9, n=3890) |
| 25-48 h | 2.20 (-0.1, n=3591) | 1.17 (+0.2, n=1816) | 2.43 (-1.8, n=3677) | 1.44 (-1.0, n=3547) |
| 49-72 h | 2.28 (+0.0, n=3226) | 1.28 (+0.3, n=1644) | 2.54 (-1.9, n=3737) | 2.06 (-1.5, n=3568) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.31 (+2.3, n=3006) | 0.97 (+0.6, n=1524) | 1.63 (-1.6, n=3184) | 1.50 (-1.2, n=3081) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.38 (-2.4, n=404) | 2.35 (+0.1, n=381) |
| Makarska | 3.19 (-3.2, n=3006) | 1.36 (+0.0, n=1524) | 4.50 (-4.5, n=3184) | 2.12 (-2.0, n=3081) |
| Hvar | 1.13 (-0.1, n=2993) | 1.03 (+0.0, n=1517) | 1.23 (-0.5, n=3170) | 1.30 (-0.9, n=3067) |
| Komiža | 1.96 (+1.5, n=1369) | 1.30 (-0.0, n=690) | 1.87 (+0.8, n=1455) | 1.13 (-0.0, n=1395) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 54%, 0.08 mm (n=5745) | caught 61%, false 48%, 0.09 mm (n=2842) | caught 90%, false 69%, 0.12 mm (n=6064) | caught 52%, false 58%, 0.09 mm (n=6019) |
| 0-24 h | caught 36%, false 45%, 0.14 mm (n=2084) | caught 63%, false 36%, 0.13 mm (n=1030) | caught 91%, false 64%, 0.17 mm (n=2110) | caught 59%, false 48%, 0.13 mm (n=2108) |
| 25-48 h | caught 10%, false 76%, 0.07 mm (n=1898) | caught 61%, false 56%, 0.11 mm (n=940) | caught 93%, false 66%, 0.12 mm (n=1940) | caught 51%, false 57%, 0.09 mm (n=1919) |
| 49-72 h | caught 11%, false 83%, 0.01 mm (n=1763) | caught 33%, false 83%, 0.04 mm (n=872) | caught 72%, false 89%, 0.06 mm (n=2014) | caught 12%, false 95%, 0.03 mm (n=1992) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 41%, 0.20 mm (n=14700) | caught 44%, false 39%, 0.19 mm (n=7260) | caught 77%, false 57%, 0.21 mm (n=15545) | caught 46%, false 45%, 0.20 mm (n=15405) |
| 0-24 h | caught 38%, false 30%, 0.33 mm (n=5380) | caught 47%, false 27%, 0.30 mm (n=2660) | caught 81%, false 45%, 0.30 mm (n=5450) | caught 51%, false 33%, 0.31 mm (n=5440) |
| 25-48 h | caught 17%, false 57%, 0.19 mm (n=4900) | caught 45%, false 44%, 0.17 mm (n=2420) | caught 80%, false 57%, 0.23 mm (n=5020) | caught 46%, false 48%, 0.21 mm (n=4960) |
| 49-72 h | caught 8%, false 82%, 0.05 mm (n=4420) | caught 15%, false 84%, 0.07 mm (n=2180) | caught 52%, false 83%, 0.08 mm (n=5075) | caught 22%, false 81%, 0.06 mm (n=5005) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2812) | 1.77 (-0.9, n=1524) | 1.79 (-1.2, n=3184) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
