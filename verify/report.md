# Forecast check

Updated 2026-12-27T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.08 (-0.2, n=6903) | 1.14 (+0.1, n=3515) | 2.48 (-2.0, n=7368) | 1.62 (-1.2, n=6986) |
| 0-24 h | 1.95 (-0.2, n=2641) | 1.05 (-0.1, n=1343) | 2.24 (-1.8, n=2697) | 1.33 (-1.0, n=2602) |
| 25-48 h | 2.12 (-0.3, n=2303) | 1.11 (+0.0, n=1172) | 2.51 (-2.1, n=2389) | 1.48 (-1.1, n=2259) |
| 49-72 h | 2.21 (-0.0, n=1959) | 1.29 (+0.2, n=1000) | 2.72 (-2.2, n=2282) | 2.11 (-1.6, n=2125) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.14 (+2.1, n=1919) | 0.96 (+0.8, n=978) | 1.60 (-1.6, n=2048) | 1.55 (-1.3, n=1944) |
| Sinj | 2.13 (-1.1, n=245) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=264) | 1.92 (-0.6, n=245) |
| Makarska | 3.14 (-3.1, n=1919) | 1.25 (-0.3, n=978) | 4.92 (-4.9, n=2048) | 2.21 (-2.2, n=1944) |
| Hvar | 1.03 (-0.2, n=1918) | 1.02 (-0.1, n=977) | 1.12 (-0.6, n=2046) | 1.28 (-0.8, n=1943) |
| Komiža | 1.90 (+1.4, n=902) | 1.34 (-0.1, n=456) | 1.78 (+0.7, n=962) | 1.14 (-0.0, n=910) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3559) | caught 61%, false 42%, 0.15 mm (n=1750) | caught 90%, false 64%, 0.17 mm (n=3792) | caught 52%, false 55%, 0.14 mm (n=3745) |
| 0-24 h | caught 36%, false 44%, 0.22 mm (n=1354) | caught 63%, false 33%, 0.19 mm (n=666) | caught 91%, false 62%, 0.25 mm (n=1386) | caught 59%, false 48%, 0.20 mm (n=1380) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1170) | caught 61%, false 50%, 0.18 mm (n=576) | caught 93%, false 61%, 0.18 mm (n=1212) | caught 51%, false 56%, 0.15 mm (n=1191) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1035) | caught 33%, false 70%, 0.06 mm (n=508) | caught 72%, false 82%, 0.07 mm (n=1194) | caught 12%, false 92%, 0.04 mm (n=1174) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.32 mm (n=9235) | caught 45%, false 35%, 0.29 mm (n=4530) | caught 79%, false 52%, 0.32 mm (n=9865) | caught 46%, false 41%, 0.31 mm (n=9720) |
| 0-24 h | caught 39%, false 29%, 0.50 mm (n=3555) | caught 48%, false 26%, 0.45 mm (n=1750) | caught 82%, false 43%, 0.45 mm (n=3640) | caught 51%, false 31%, 0.47 mm (n=3620) |
| 25-48 h | caught 17%, false 57%, 0.31 mm (n=3080) | caught 46%, false 40%, 0.27 mm (n=1510) | caught 83%, false 53%, 0.35 mm (n=3200) | caught 46%, false 46%, 0.33 mm (n=3140) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2600) | caught 14%, false 82%, 0.11 mm (n=1270) | caught 56%, false 79%, 0.12 mm (n=3025) | caught 17%, false 79%, 0.09 mm (n=2960) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.06 (-0.9, n=1810) | 1.90 (-1.0, n=978) | 1.98 (-1.4, n=2048) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
