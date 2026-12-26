# Forecast check

Updated 2026-12-26T06:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=5468) | 1.07 (+0.0, n=2795) | 2.31 (-1.9, n=5886) | 1.65 (-1.3, n=5487) |
| 0-24 h | 1.81 (-0.3, n=2166) | 0.98 (-0.1, n=1103) | 2.08 (-1.7, n=2236) | 1.35 (-1.1, n=2122) |
| 25-48 h | 2.04 (-0.5, n=1823) | 1.03 (+0.0, n=932) | 2.34 (-1.9, n=1909) | 1.54 (-1.2, n=1779) |
| 49-72 h | 2.15 (-0.2, n=1479) | 1.24 (+0.3, n=760) | 2.55 (-2.0, n=1741) | 2.16 (-1.7, n=1586) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1536) | 1.01 (+0.8, n=786) | 1.36 (-1.3, n=1651) | 1.56 (-1.3, n=1544) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.12 (-3.1, n=203) | 1.80 (-0.9, n=183) |
| Makarska | 3.15 (-3.1, n=1536) | 1.13 (-0.4, n=786) | 4.70 (-4.7, n=1651) | 2.24 (-2.2, n=1544) |
| Hvar | 1.00 (-0.3, n=1535) | 0.90 (-0.2, n=785) | 1.01 (-0.7, n=1649) | 1.34 (-1.0, n=1543) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=732) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.17 mm (n=2793) | caught 61%, false 42%, 0.19 mm (n=1366) | caught 90%, false 64%, 0.22 mm (n=2998) | caught 52%, false 55%, 0.17 mm (n=2945) |
| 0-24 h | caught 36%, false 44%, 0.27 mm (n=1100) | caught 63%, false 33%, 0.24 mm (n=538) | caught 91%, false 62%, 0.31 mm (n=1136) | caught 59%, false 48%, 0.25 mm (n=1124) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=914) | caught 61%, false 50%, 0.23 mm (n=448) | caught 93%, false 61%, 0.23 mm (n=956) | caught 51%, false 56%, 0.19 mm (n=935) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=779) | caught 33%, false 70%, 0.09 mm (n=380) | caught 72%, false 82%, 0.09 mm (n=906) | caught 12%, false 92%, 0.06 mm (n=886) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.40 mm (n=7320) | caught 45%, false 35%, 0.37 mm (n=3570) | caught 79%, false 52%, 0.40 mm (n=7880) | caught 46%, false 41%, 0.39 mm (n=7720) |
| 0-24 h | caught 39%, false 29%, 0.61 mm (n=2920) | caught 48%, false 26%, 0.55 mm (n=1430) | caught 82%, false 43%, 0.54 mm (n=3015) | caught 51%, false 31%, 0.57 mm (n=2980) |
| 25-48 h | caught 17%, false 57%, 0.39 mm (n=2440) | caught 46%, false 40%, 0.34 mm (n=1190) | caught 83%, false 53%, 0.44 mm (n=2560) | caught 46%, false 46%, 0.42 mm (n=2500) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=1960) | caught 14%, false 82%, 0.15 mm (n=950) | caught 56%, false 79%, 0.16 mm (n=2305) | caught 17%, false 79%, 0.12 mm (n=2240) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.06 (-0.7, n=1459) | 1.90 (-0.8, n=786) | 1.90 (-1.2, n=1651) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
