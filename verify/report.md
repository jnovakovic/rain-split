# Forecast check

Updated 2026-12-26T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=5288) | 1.06 (+0.1, n=2705) | 2.27 (-1.8, n=5691) | 1.60 (-1.2, n=5301) |
| 0-24 h | 1.78 (-0.3, n=2106) | 0.98 (-0.1, n=1073) | 2.05 (-1.6, n=2170) | 1.31 (-1.1, n=2062) |
| 25-48 h | 2.02 (-0.5, n=1763) | 1.03 (+0.0, n=902) | 2.31 (-1.9, n=1849) | 1.50 (-1.2, n=1719) |
| 49-72 h | 2.14 (-0.2, n=1419) | 1.24 (+0.4, n=730) | 2.50 (-2.0, n=1672) | 2.09 (-1.6, n=1520) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1476) | 1.02 (+0.9, n=756) | 1.30 (-1.2, n=1587) | 1.47 (-1.2, n=1482) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=202) | 1.80 (-0.9, n=183) |
| Makarska | 3.10 (-3.1, n=1476) | 1.12 (-0.3, n=756) | 4.64 (-4.6, n=1587) | 2.21 (-2.2, n=1482) |
| Hvar | 0.97 (-0.3, n=1475) | 0.89 (-0.2, n=755) | 1.00 (-0.6, n=1585) | 1.30 (-0.9, n=1481) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=730) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.17 mm (n=2673) | caught 61%, false 42%, 0.20 mm (n=1306) | caught 90%, false 64%, 0.23 mm (n=2870) | caught 52%, false 55%, 0.18 mm (n=2821) |
| 0-24 h | caught 36%, false 44%, 0.28 mm (n=1060) | caught 63%, false 33%, 0.25 mm (n=518) | caught 91%, false 62%, 0.32 mm (n=1094) | caught 59%, false 48%, 0.26 mm (n=1084) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=874) | caught 61%, false 50%, 0.24 mm (n=428) | caught 93%, false 61%, 0.24 mm (n=916) | caught 51%, false 56%, 0.20 mm (n=895) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=739) | caught 33%, false 70%, 0.09 mm (n=360) | caught 72%, false 82%, 0.10 mm (n=860) | caught 12%, false 92%, 0.06 mm (n=842) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.42 mm (n=7020) | caught 45%, false 35%, 0.39 mm (n=3420) | caught 79%, false 52%, 0.41 mm (n=7560) | caught 46%, false 41%, 0.40 mm (n=7410) |
| 0-24 h | caught 39%, false 29%, 0.63 mm (n=2820) | caught 48%, false 26%, 0.57 mm (n=1380) | caught 82%, false 43%, 0.56 mm (n=2910) | caught 51%, false 31%, 0.59 mm (n=2880) |
| 25-48 h | caught 17%, false 57%, 0.40 mm (n=2340) | caught 46%, false 40%, 0.35 mm (n=1140) | caught 83%, false 53%, 0.46 mm (n=2460) | caught 46%, false 46%, 0.44 mm (n=2400) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1860) | caught 14%, false 82%, 0.16 mm (n=900) | caught 56%, false 79%, 0.17 mm (n=2190) | caught 17%, false 79%, 0.12 mm (n=2130) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-0.7, n=1404) | 1.84 (-0.8, n=756) | 1.85 (-1.2, n=1587) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
