# Forecast check

Updated 2026-12-30T12:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.23 (-0.1, n=9875) | 1.21 (+0.2, n=5009) | 2.45 (-1.8, n=10497) | 1.64 (-1.2, n=10096) |
| 0-24 h | 2.13 (-0.1, n=3642) | 1.15 (+0.1, n=1841) | 2.29 (-1.7, n=3707) | 1.34 (-1.0, n=3598) |
| 25-48 h | 2.24 (-0.1, n=3299) | 1.19 (+0.2, n=1670) | 2.46 (-1.8, n=3385) | 1.49 (-1.0, n=3255) |
| 49-72 h | 2.33 (+0.1, n=2934) | 1.32 (+0.4, n=1498) | 2.61 (-1.9, n=3405) | 2.12 (-1.6, n=3243) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.36 (+2.3, n=2754) | 0.95 (+0.6, n=1398) | 1.69 (-1.6, n=2926) | 1.59 (-1.3, n=2819) |
| Sinj | 2.53 (-0.4, n=341) | 2.46 (+0.2, n=174) | 3.49 (-2.5, n=367) | 2.45 (+0.1, n=344) |
| Makarska | 3.19 (-3.2, n=2754) | 1.40 (+0.1, n=1398) | 4.50 (-4.5, n=2926) | 2.10 (-2.0, n=2819) |
| Hvar | 1.20 (-0.1, n=2753) | 1.09 (+0.1, n=1397) | 1.28 (-0.5, n=2924) | 1.35 (-0.9, n=2818) |
| Komiža | 2.01 (+1.5, n=1273) | 1.32 (+0.0, n=642) | 1.92 (+0.8, n=1354) | 1.14 (-0.1, n=1296) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5241) | caught 61%, false 42%, 0.10 mm (n=2590) | caught 90%, false 64%, 0.12 mm (n=5548) | caught 52%, false 55%, 0.09 mm (n=5495) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1916) | caught 63%, false 33%, 0.14 mm (n=946) | caught 91%, false 62%, 0.18 mm (n=1952) | caught 59%, false 48%, 0.14 mm (n=1940) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1730) | caught 61%, false 50%, 0.12 mm (n=856) | caught 93%, false 61%, 0.12 mm (n=1772) | caught 51%, false 56%, 0.10 mm (n=1751) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1595) | caught 33%, false 70%, 0.04 mm (n=788) | caught 72%, false 82%, 0.05 mm (n=1824) | caught 12%, false 92%, 0.03 mm (n=1804) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13440) | caught 44%, false 35%, 0.20 mm (n=6630) | caught 78%, false 52%, 0.22 mm (n=14255) | caught 45%, false 41%, 0.21 mm (n=14095) |
| 0-24 h | caught 38%, false 29%, 0.36 mm (n=4960) | caught 48%, false 26%, 0.32 mm (n=2450) | caught 81%, false 43%, 0.32 mm (n=5055) | caught 50%, false 31%, 0.34 mm (n=5020) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4480) | caught 45%, false 40%, 0.18 mm (n=2210) | caught 81%, false 53%, 0.24 mm (n=4600) | caught 45%, false 46%, 0.23 mm (n=4540) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4000) | caught 12%, false 82%, 0.07 mm (n=1970) | caught 52%, false 79%, 0.08 mm (n=4600) | caught 16%, false 79%, 0.06 mm (n=4535) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2581) | 1.77 (-1.0, n=1398) | 1.76 (-1.2, n=2926) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
