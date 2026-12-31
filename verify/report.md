# Forecast check

Updated 2026-12-31T07:54Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.19 (-0.1, n=10699) | 1.19 (+0.2, n=5423) | 2.42 (-1.8, n=11353) | 1.60 (-1.2, n=10957) |
| 0-24 h | 2.11 (-0.2, n=3914) | 1.13 (+0.1, n=1979) | 2.28 (-1.7, n=3975) | 1.32 (-0.9, n=3874) |
| 25-48 h | 2.21 (-0.1, n=3575) | 1.17 (+0.2, n=1808) | 2.43 (-1.8, n=3661) | 1.45 (-1.0, n=3531) |
| 49-72 h | 2.29 (+0.0, n=3210) | 1.28 (+0.3, n=1636) | 2.55 (-1.9, n=3717) | 2.07 (-1.5, n=3552) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.31 (+2.3, n=2993) | 0.97 (+0.6, n=1518) | 1.64 (-1.6, n=3173) | 1.51 (-1.2, n=3069) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.38 (-2.4, n=404) | 2.35 (+0.1, n=381) |
| Makarska | 3.20 (-3.2, n=2993) | 1.36 (+0.0, n=1518) | 4.50 (-4.5, n=3173) | 2.12 (-2.0, n=3069) |
| Hvar | 1.13 (-0.1, n=2980) | 1.03 (+0.1, n=1511) | 1.23 (-0.5, n=3159) | 1.30 (-0.9, n=3055) |
| Komiža | 1.98 (+1.5, n=1356) | 1.31 (-0.0, n=684) | 1.89 (+0.8, n=1444) | 1.13 (-0.0, n=1383) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 53%, 0.08 mm (n=5719) | caught 61%, false 48%, 0.10 mm (n=2830) | caught 90%, false 69%, 0.11 mm (n=6042) | caught 52%, false 58%, 0.09 mm (n=5995) |
| 0-24 h | caught 36%, false 44%, 0.14 mm (n=2074) | caught 63%, false 36%, 0.13 mm (n=1026) | caught 91%, false 63%, 0.17 mm (n=2106) | caught 59%, false 48%, 0.13 mm (n=2100) |
| 25-48 h | caught 10%, false 75%, 0.07 mm (n=1890) | caught 61%, false 56%, 0.11 mm (n=936) | caught 93%, false 65%, 0.12 mm (n=1932) | caught 51%, false 57%, 0.09 mm (n=1911) |
| 49-72 h | caught 11%, false 82%, 0.01 mm (n=1755) | caught 33%, false 83%, 0.04 mm (n=868) | caught 72%, false 88%, 0.05 mm (n=2004) | caught 12%, false 95%, 0.03 mm (n=1984) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 40%, 0.20 mm (n=14635) | caught 44%, false 39%, 0.19 mm (n=7230) | caught 77%, false 56%, 0.21 mm (n=15490) | caught 46%, false 45%, 0.20 mm (n=15345) |
| 0-24 h | caught 38%, false 29%, 0.33 mm (n=5355) | caught 47%, false 27%, 0.30 mm (n=2650) | caught 81%, false 44%, 0.30 mm (n=5440) | caught 51%, false 32%, 0.31 mm (n=5420) |
| 25-48 h | caught 17%, false 56%, 0.19 mm (n=4880) | caught 45%, false 44%, 0.17 mm (n=2410) | caught 80%, false 56%, 0.23 mm (n=5000) | caught 46%, false 48%, 0.21 mm (n=4940) |
| 49-72 h | caught 8%, false 80%, 0.05 mm (n=4400) | caught 15%, false 83%, 0.07 mm (n=2170) | caught 52%, false 83%, 0.08 mm (n=5050) | caught 22%, false 81%, 0.06 mm (n=4985) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2800) | 1.77 (-0.9, n=1518) | 1.79 (-1.2, n=3173) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
