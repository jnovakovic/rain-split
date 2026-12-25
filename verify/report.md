# Forecast check

Updated 2026-12-25T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4256) | 1.09 (+0.2, n=2189) | 2.14 (-1.7, n=4615) | 1.51 (-1.1, n=4227) |
| 0-24 h | 1.73 (-0.3, n=1762) | 0.99 (+0.0, n=901) | 1.91 (-1.5, n=1826) | 1.23 (-1.0, n=1718) |
| 25-48 h | 1.99 (-0.4, n=1419) | 1.03 (+0.2, n=730) | 2.18 (-1.7, n=1505) | 1.44 (-1.1, n=1375) |
| 49-72 h | 2.16 (-0.2, n=1075) | 1.34 (+0.6, n=558) | 2.42 (-1.8, n=1284) | 2.02 (-1.4, n=1134) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.9, n=1188) | 1.11 (+1.1, n=612) | 1.06 (-1.0, n=1287) | 1.30 (-0.9, n=1182) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.82 (-2.8, n=164) | 1.83 (-0.7, n=146) |
| Makarska | 2.92 (-2.9, n=1188) | 1.11 (-0.2, n=612) | 4.36 (-4.4, n=1287) | 2.02 (-2.0, n=1182) |
| Hvar | 0.98 (-0.4, n=1187) | 0.88 (-0.2, n=611) | 1.05 (-0.7, n=1285) | 1.30 (-1.0, n=1181) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=592) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.22 mm (n=2097) | caught 61%, false 42%, 0.26 mm (n=1018) | caught 90%, false 64%, 0.29 mm (n=2270) | caught 52%, false 55%, 0.23 mm (n=2221) |
| 0-24 h | caught 36%, false 44%, 0.34 mm (n=868) | caught 63%, false 33%, 0.30 mm (n=422) | caught 91%, false 62%, 0.39 mm (n=902) | caught 59%, false 48%, 0.32 mm (n=892) |
| 25-48 h | caught 10%, false 73%, 0.21 mm (n=682) | caught 61%, false 50%, 0.31 mm (n=332) | caught 93%, false 61%, 0.30 mm (n=724) | caught 51%, false 56%, 0.26 mm (n=703) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=547) | caught 33%, false 70%, 0.12 mm (n=264) | caught 72%, false 82%, 0.13 mm (n=644) | caught 12%, false 92%, 0.08 mm (n=626) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.53 mm (n=5580) | caught 45%, false 35%, 0.49 mm (n=2700) | caught 80%, false 52%, 0.51 mm (n=6060) | caught 46%, false 40%, 0.51 mm (n=5910) |
| 0-24 h | caught 39%, false 29%, 0.76 mm (n=2340) | caught 48%, false 26%, 0.69 mm (n=1140) | caught 83%, false 43%, 0.67 mm (n=2430) | caught 51%, false 30%, 0.70 mm (n=2400) |
| 25-48 h | caught 17%, false 57%, 0.51 mm (n=1860) | caught 46%, false 40%, 0.45 mm (n=900) | caught 83%, false 53%, 0.57 mm (n=1980) | caught 46%, false 45%, 0.54 mm (n=1920) |
| 49-72 h | caught 6%, false 80%, 0.15 mm (n=1380) | caught 14%, false 82%, 0.22 mm (n=660) | caught 56%, false 78%, 0.22 mm (n=1650) | caught 17%, false 79%, 0.16 mm (n=1590) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.4, n=1140) | 1.73 (-0.5, n=612) | 1.77 (-1.0, n=1287) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
