# Forecast check

Updated 2026-12-31T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10415) | 1.19 (+0.2, n=5279) | 2.42 (-1.8, n=11060) | 1.62 (-1.2, n=10658) |
| 0-24 h | 2.12 (-0.1, n=3822) | 1.13 (+0.1, n=1931) | 2.27 (-1.7, n=3887) | 1.34 (-0.9, n=3778) |
| 25-48 h | 2.22 (-0.1, n=3479) | 1.17 (+0.2, n=1760) | 2.43 (-1.8, n=3565) | 1.46 (-1.0, n=3435) |
| 49-72 h | 2.31 (+0.1, n=3114) | 1.28 (+0.4, n=1588) | 2.56 (-1.9, n=3608) | 2.08 (-1.5, n=3445) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.33 (+2.3, n=2910) | 0.96 (+0.6, n=1476) | 1.64 (-1.6, n=3087) | 1.54 (-1.3, n=2982) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.40 (-2.4, n=392) | 2.42 (+0.1, n=368) |
| Makarska | 3.20 (-3.2, n=2910) | 1.36 (+0.1, n=1476) | 4.47 (-4.5, n=3087) | 2.11 (-2.0, n=2982) |
| Hvar | 1.16 (-0.1, n=2897) | 1.04 (+0.1, n=1469) | 1.24 (-0.5, n=3074) | 1.32 (-0.9, n=2968) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1420) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5553) | caught 61%, false 43%, 0.10 mm (n=2746) | caught 90%, false 65%, 0.11 mm (n=5870) | caught 52%, false 57%, 0.09 mm (n=5821) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=2020) | caught 63%, false 33%, 0.13 mm (n=998) | caught 91%, false 62%, 0.17 mm (n=2054) | caught 59%, false 48%, 0.14 mm (n=2044) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1834) | caught 61%, false 52%, 0.11 mm (n=908) | caught 93%, false 61%, 0.12 mm (n=1876) | caught 51%, false 57%, 0.10 mm (n=1855) |
| 49-72 h | caught 11%, false 60%, 0.01 mm (n=1699) | caught 33%, false 70%, 0.04 mm (n=840) | caught 72%, false 82%, 0.05 mm (n=1940) | caught 12%, false 93%, 0.03 mm (n=1922) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=14220) | caught 44%, false 36%, 0.19 mm (n=7020) | caught 78%, false 53%, 0.21 mm (n=15060) | caught 45%, false 42%, 0.20 mm (n=14910) |
| 0-24 h | caught 38%, false 29%, 0.34 mm (n=5220) | caught 48%, false 26%, 0.31 mm (n=2580) | caught 81%, false 43%, 0.31 mm (n=5310) | caught 50%, false 31%, 0.32 mm (n=5280) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4740) | caught 45%, false 41%, 0.17 mm (n=2340) | caught 81%, false 53%, 0.23 mm (n=4860) | caught 45%, false 46%, 0.22 mm (n=4800) |
| 49-72 h | caught 6%, false 81%, 0.05 mm (n=4260) | caught 12%, false 82%, 0.07 mm (n=2100) | caught 52%, false 79%, 0.08 mm (n=4890) | caught 16%, false 82%, 0.05 mm (n=4830) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.7, n=2724) | 1.76 (-0.9, n=1476) | 1.77 (-1.2, n=3087) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
