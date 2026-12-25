# Forecast check

Updated 2026-12-25T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.3, n=5080) | 1.07 (+0.1, n=2603) | 2.23 (-1.8, n=5471) | 1.55 (-1.2, n=5088) |
| 0-24 h | 1.76 (-0.3, n=2034) | 0.98 (-0.1, n=1039) | 2.02 (-1.6, n=2094) | 1.27 (-1.0, n=1994) |
| 25-48 h | 2.00 (-0.5, n=1695) | 1.03 (+0.1, n=868) | 2.27 (-1.8, n=1781) | 1.46 (-1.1, n=1651) |
| 49-72 h | 2.12 (-0.2, n=1351) | 1.26 (+0.4, n=696) | 2.45 (-1.9, n=1596) | 2.03 (-1.5, n=1443) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=1415) | 1.03 (+1.0, n=726) | 1.23 (-1.2, n=1523) | 1.39 (-1.1, n=1419) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.03 (-3.0, n=1415) | 1.11 (-0.3, n=726) | 4.57 (-4.6, n=1523) | 2.15 (-2.1, n=1419) |
| Hvar | 0.96 (-0.3, n=1414) | 0.91 (-0.2, n=725) | 1.02 (-0.7, n=1521) | 1.27 (-0.9, n=1418) |
| Komiža | 1.77 (+1.1, n=662) | 1.31 (-0.0, n=336) | 1.69 (+0.9, n=715) | 1.11 (-0.2, n=661) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2551) | caught 61%, false 42%, 0.21 mm (n=1246) | caught 90%, false 64%, 0.24 mm (n=2742) | caught 52%, false 55%, 0.19 mm (n=2695) |
| 0-24 h | caught 36%, false 44%, 0.29 mm (n=1018) | caught 63%, false 33%, 0.26 mm (n=498) | caught 91%, false 62%, 0.33 mm (n=1050) | caught 59%, false 48%, 0.27 mm (n=1044) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=834) | caught 61%, false 50%, 0.25 mm (n=408) | caught 93%, false 61%, 0.25 mm (n=876) | caught 51%, false 56%, 0.21 mm (n=855) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=699) | caught 33%, false 70%, 0.10 mm (n=340) | caught 72%, false 82%, 0.10 mm (n=816) | caught 12%, false 92%, 0.07 mm (n=796) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.44 mm (n=6715) | caught 45%, false 35%, 0.41 mm (n=3270) | caught 79%, false 52%, 0.43 mm (n=7240) | caught 46%, false 40%, 0.42 mm (n=7095) |
| 0-24 h | caught 39%, false 29%, 0.66 mm (n=2715) | caught 48%, false 26%, 0.59 mm (n=1330) | caught 82%, false 43%, 0.58 mm (n=2800) | caught 51%, false 30%, 0.61 mm (n=2780) |
| 25-48 h | caught 17%, false 57%, 0.42 mm (n=2240) | caught 46%, false 40%, 0.37 mm (n=1090) | caught 83%, false 53%, 0.48 mm (n=2360) | caught 46%, false 45%, 0.45 mm (n=2300) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1760) | caught 14%, false 82%, 0.17 mm (n=850) | caught 56%, false 79%, 0.18 mm (n=2080) | caught 17%, false 79%, 0.13 mm (n=2015) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=1348) | 1.77 (-0.7, n=726) | 1.79 (-1.1, n=1523) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
