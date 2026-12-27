# Forecast check

Updated 2026-12-27T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=6848) | 1.13 (+0.1, n=3485) | 2.47 (-2.0, n=7313) | 1.62 (-1.2, n=6926) |
| 0-24 h | 1.95 (-0.2, n=2626) | 1.05 (-0.1, n=1333) | 2.24 (-1.8, n=2687) | 1.33 (-1.0, n=2582) |
| 25-48 h | 2.12 (-0.3, n=2283) | 1.10 (+0.0, n=1162) | 2.51 (-2.0, n=2369) | 1.48 (-1.1, n=2239) |
| 49-72 h | 2.22 (-0.0, n=1939) | 1.28 (+0.3, n=990) | 2.72 (-2.2, n=2257) | 2.12 (-1.6, n=2105) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=1908) | 0.96 (+0.7, n=972) | 1.60 (-1.6, n=2037) | 1.55 (-1.3, n=1932) |
| Sinj | 2.09 (-1.0, n=234) | 1.73 (-0.4, n=120) | 3.32 (-3.2, n=253) | 1.87 (-0.5, n=233) |
| Makarska | 3.15 (-3.1, n=1908) | 1.24 (-0.3, n=972) | 4.92 (-4.9, n=2037) | 2.21 (-2.2, n=1932) |
| Hvar | 1.03 (-0.2, n=1907) | 1.02 (-0.1, n=971) | 1.12 (-0.6, n=2035) | 1.28 (-0.8, n=1931) |
| Komiža | 1.92 (+1.4, n=891) | 1.34 (-0.0, n=450) | 1.78 (+0.8, n=951) | 1.15 (-0.0, n=898) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3537) | caught 61%, false 42%, 0.15 mm (n=1738) | caught 90%, false 64%, 0.17 mm (n=3770) | caught 52%, false 55%, 0.14 mm (n=3721) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1348) | caught 63%, false 33%, 0.19 mm (n=662) | caught 91%, false 62%, 0.25 mm (n=1382) | caught 59%, false 48%, 0.20 mm (n=1372) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1162) | caught 61%, false 50%, 0.18 mm (n=572) | caught 93%, false 61%, 0.18 mm (n=1204) | caught 51%, false 56%, 0.15 mm (n=1183) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1027) | caught 33%, false 70%, 0.06 mm (n=504) | caught 72%, false 82%, 0.07 mm (n=1184) | caught 12%, false 92%, 0.04 mm (n=1166) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.32 mm (n=9180) | caught 45%, false 35%, 0.30 mm (n=4500) | caught 79%, false 52%, 0.32 mm (n=9810) | caught 46%, false 41%, 0.31 mm (n=9660) |
| 0-24 h | caught 39%, false 29%, 0.50 mm (n=3540) | caught 48%, false 26%, 0.45 mm (n=1740) | caught 82%, false 43%, 0.45 mm (n=3630) | caught 51%, false 31%, 0.47 mm (n=3600) |
| 25-48 h | caught 17%, false 57%, 0.31 mm (n=3060) | caught 46%, false 40%, 0.27 mm (n=1500) | caught 83%, false 53%, 0.35 mm (n=3180) | caught 46%, false 46%, 0.34 mm (n=3120) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2580) | caught 14%, false 82%, 0.12 mm (n=1260) | caught 56%, false 79%, 0.12 mm (n=3000) | caught 17%, false 79%, 0.09 mm (n=2940) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.07 (-0.9, n=1800) | 1.91 (-1.0, n=972) | 1.99 (-1.4, n=2037) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
