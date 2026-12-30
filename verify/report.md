# Forecast check

Updated 2026-12-30T21:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.21 (-0.1, n=10283) | 1.19 (+0.2, n=5213) | 2.42 (-1.8, n=10906) | 1.62 (-1.2, n=10518) |
| 0-24 h | 2.11 (-0.1, n=3778) | 1.13 (+0.1, n=1909) | 2.27 (-1.7, n=3824) | 1.34 (-0.9, n=3734) |
| 25-48 h | 2.22 (-0.1, n=3435) | 1.18 (+0.2, n=1738) | 2.43 (-1.8, n=3521) | 1.47 (-1.0, n=3391) |
| 49-72 h | 2.31 (+0.1, n=3070) | 1.29 (+0.4, n=1566) | 2.56 (-1.9, n=3561) | 2.08 (-1.6, n=3393) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.34 (+2.3, n=2862) | 0.96 (+0.6, n=1452) | 1.65 (-1.6, n=3034) | 1.55 (-1.3, n=2931) |
| Sinj | 2.48 (-0.4, n=365) | 2.35 (+0.2, n=186) | 3.40 (-2.4, n=390) | 2.42 (+0.1, n=368) |
| Makarska | 3.18 (-3.1, n=2862) | 1.37 (+0.1, n=1452) | 4.46 (-4.5, n=3034) | 2.10 (-2.0, n=2931) |
| Hvar | 1.17 (-0.1, n=2861) | 1.05 (+0.1, n=1451) | 1.25 (-0.5, n=3032) | 1.33 (-0.9, n=2930) |
| Komiža | 2.00 (+1.5, n=1333) | 1.31 (+0.0, n=672) | 1.91 (+0.8, n=1416) | 1.15 (-0.0, n=1358) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.08 mm (n=5457) | caught 61%, false 42%, 0.10 mm (n=2698) | caught 90%, false 64%, 0.11 mm (n=5764) | caught 52%, false 56%, 0.09 mm (n=5719) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1988) | caught 63%, false 33%, 0.13 mm (n=982) | caught 91%, false 62%, 0.17 mm (n=2014) | caught 59%, false 48%, 0.14 mm (n=2012) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1802) | caught 61%, false 51%, 0.12 mm (n=892) | caught 93%, false 61%, 0.12 mm (n=1844) | caught 51%, false 56%, 0.10 mm (n=1823) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1667) | caught 33%, false 70%, 0.04 mm (n=824) | caught 72%, false 82%, 0.05 mm (n=1906) | caught 12%, false 92%, 0.03 mm (n=1884) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=13980) | caught 44%, false 36%, 0.19 mm (n=6900) | caught 78%, false 52%, 0.21 mm (n=14795) | caught 45%, false 41%, 0.20 mm (n=14655) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5140) | caught 48%, false 26%, 0.31 mm (n=2540) | caught 81%, false 43%, 0.31 mm (n=5210) | caught 50%, false 31%, 0.33 mm (n=5200) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4660) | caught 45%, false 40%, 0.17 mm (n=2300) | caught 81%, false 53%, 0.24 mm (n=4780) | caught 45%, false 46%, 0.22 mm (n=4720) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4180) | caught 12%, false 82%, 0.07 mm (n=2060) | caught 52%, false 79%, 0.08 mm (n=4805) | caught 16%, false 79%, 0.06 mm (n=4735) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.8, n=2680) | 1.75 (-0.9, n=1452) | 1.76 (-1.2, n=3034) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
