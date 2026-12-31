# Forecast check

Updated 2026-12-31T10:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.18 (-0.1, n=10799) | 1.18 (+0.2, n=5471) | 2.41 (-1.8, n=11473) | 1.60 (-1.2, n=11053) |
| 0-24 h | 2.09 (-0.2, n=3950) | 1.13 (+0.1, n=1995) | 2.27 (-1.7, n=4023) | 1.32 (-0.9, n=3906) |
| 25-48 h | 2.19 (-0.1, n=3607) | 1.17 (+0.2, n=1824) | 2.42 (-1.8, n=3693) | 1.44 (-1.0, n=3563) |
| 49-72 h | 2.27 (+0.0, n=3242) | 1.28 (+0.3, n=1652) | 2.54 (-1.9, n=3757) | 2.06 (-1.5, n=3584) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.31 (+2.3, n=3018) | 0.97 (+0.7, n=1530) | 1.63 (-1.5, n=3204) | 1.50 (-1.2, n=3093) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.37 (-2.4, n=405) | 2.35 (+0.1, n=381) |
| Makarska | 3.18 (-3.1, n=3018) | 1.36 (+0.0, n=1530) | 4.49 (-4.5, n=3204) | 2.12 (-2.0, n=3093) |
| Hvar | 1.12 (-0.1, n=3005) | 1.03 (+0.0, n=1523) | 1.23 (-0.5, n=3190) | 1.30 (-0.9, n=3079) |
| Komiža | 1.95 (+1.5, n=1381) | 1.30 (-0.0, n=696) | 1.86 (+0.8, n=1470) | 1.12 (-0.0, n=1407) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 56%, 0.08 mm (n=5769) | caught 61%, false 48%, 0.09 mm (n=2854) | caught 90%, false 70%, 0.12 mm (n=6104) | caught 52%, false 59%, 0.09 mm (n=6043) |
| 0-24 h | caught 36%, false 45%, 0.14 mm (n=2092) | caught 63%, false 36%, 0.13 mm (n=1034) | caught 91%, false 65%, 0.17 mm (n=2132) | caught 59%, false 48%, 0.13 mm (n=2116) |
| 25-48 h | caught 10%, false 77%, 0.07 mm (n=1906) | caught 61%, false 56%, 0.11 mm (n=944) | caught 93%, false 67%, 0.12 mm (n=1948) | caught 51%, false 57%, 0.09 mm (n=1927) |
| 49-72 h | caught 11%, false 86%, 0.02 mm (n=1771) | caught 33%, false 83%, 0.04 mm (n=876) | caught 72%, false 89%, 0.06 mm (n=2024) | caught 12%, false 95%, 0.03 mm (n=2000) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 41%, 0.20 mm (n=14760) | caught 43%, false 39%, 0.19 mm (n=7290) | caught 77%, false 57%, 0.21 mm (n=15645) | caught 45%, false 46%, 0.20 mm (n=15465) |
| 0-24 h | caught 37%, false 30%, 0.33 mm (n=5400) | caught 47%, false 27%, 0.30 mm (n=2670) | caught 81%, false 46%, 0.30 mm (n=5505) | caught 50%, false 33%, 0.31 mm (n=5460) |
| 25-48 h | caught 17%, false 58%, 0.19 mm (n=4920) | caught 44%, false 44%, 0.17 mm (n=2430) | caught 79%, false 57%, 0.23 mm (n=5040) | caught 45%, false 49%, 0.21 mm (n=4980) |
| 49-72 h | caught 7%, false 83%, 0.05 mm (n=4440) | caught 14%, false 84%, 0.07 mm (n=2190) | caught 52%, false 83%, 0.08 mm (n=5100) | caught 22%, false 82%, 0.06 mm (n=5025) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2823) | 1.77 (-0.9, n=1530) | 1.80 (-1.2, n=3204) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
