# Forecast check

Updated 2026-12-30T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.22 (-0.1, n=9923) | 1.21 (+0.2, n=5033) | 2.45 (-1.8, n=10541) | 1.63 (-1.2, n=10148) |
| 0-24 h | 2.13 (-0.1, n=3658) | 1.15 (+0.1, n=1849) | 2.29 (-1.7, n=3719) | 1.34 (-1.0, n=3614) |
| 25-48 h | 2.24 (-0.1, n=3315) | 1.19 (+0.2, n=1678) | 2.46 (-1.8, n=3401) | 1.48 (-1.0, n=3271) |
| 49-72 h | 2.32 (+0.1, n=2950) | 1.32 (+0.4, n=1506) | 2.60 (-1.9, n=3421) | 2.11 (-1.6, n=3263) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.36 (+2.3, n=2766) | 0.95 (+0.6, n=1404) | 1.68 (-1.6, n=2937) | 1.59 (-1.3, n=2832) |
| Sinj | 2.53 (-0.4, n=341) | 2.46 (+0.2, n=174) | 3.49 (-2.5, n=367) | 2.45 (+0.1, n=344) |
| Makarska | 3.18 (-3.2, n=2766) | 1.40 (+0.1, n=1404) | 4.49 (-4.5, n=2937) | 2.10 (-2.0, n=2832) |
| Hvar | 1.19 (-0.1, n=2765) | 1.08 (+0.1, n=1403) | 1.28 (-0.5, n=2935) | 1.34 (-0.9, n=2831) |
| Komiža | 2.00 (+1.5, n=1285) | 1.33 (+0.0, n=648) | 1.91 (+0.8, n=1365) | 1.14 (-0.1, n=1309) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5265) | caught 61%, false 42%, 0.10 mm (n=2602) | caught 90%, false 64%, 0.12 mm (n=5570) | caught 52%, false 55%, 0.09 mm (n=5521) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1924) | caught 63%, false 33%, 0.14 mm (n=950) | caught 91%, false 62%, 0.18 mm (n=1958) | caught 59%, false 48%, 0.14 mm (n=1948) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1738) | caught 61%, false 50%, 0.12 mm (n=860) | caught 93%, false 61%, 0.12 mm (n=1780) | caught 51%, false 56%, 0.10 mm (n=1759) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1603) | caught 33%, false 70%, 0.04 mm (n=792) | caught 72%, false 82%, 0.05 mm (n=1832) | caught 12%, false 92%, 0.03 mm (n=1814) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13500) | caught 44%, false 35%, 0.20 mm (n=6660) | caught 78%, false 52%, 0.22 mm (n=14310) | caught 45%, false 41%, 0.21 mm (n=14160) |
| 0-24 h | caught 38%, false 29%, 0.36 mm (n=4980) | caught 48%, false 26%, 0.32 mm (n=2460) | caught 81%, false 43%, 0.32 mm (n=5070) | caught 50%, false 31%, 0.34 mm (n=5040) |
| 25-48 h | caught 17%, false 57%, 0.21 mm (n=4500) | caught 45%, false 40%, 0.18 mm (n=2220) | caught 81%, false 53%, 0.24 mm (n=4620) | caught 45%, false 46%, 0.23 mm (n=4560) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4020) | caught 12%, false 82%, 0.07 mm (n=1980) | caught 52%, false 79%, 0.08 mm (n=4620) | caught 16%, false 79%, 0.06 mm (n=4560) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.9, n=2592) | 1.77 (-1.0, n=1404) | 1.75 (-1.2, n=2937) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
