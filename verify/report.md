# Forecast check

Updated 2026-12-25T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=5036) | 1.08 (+0.1, n=2579) | 2.22 (-1.8, n=5427) | 1.54 (-1.2, n=5040) |
| 0-24 h | 1.75 (-0.3, n=2022) | 0.98 (-0.1, n=1031) | 2.01 (-1.6, n=2086) | 1.27 (-1.0, n=1978) |
| 25-48 h | 2.00 (-0.5, n=1679) | 1.04 (+0.1, n=860) | 2.27 (-1.8, n=1765) | 1.46 (-1.1, n=1635) |
| 49-72 h | 2.12 (-0.2, n=1335) | 1.27 (+0.4, n=688) | 2.44 (-1.9, n=1576) | 2.03 (-1.5, n=1427) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=1404) | 1.03 (+1.0, n=720) | 1.22 (-1.2, n=1512) | 1.37 (-1.1, n=1407) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.03 (-3.0, n=1404) | 1.12 (-0.3, n=720) | 4.56 (-4.6, n=1512) | 2.15 (-2.1, n=1407) |
| Hvar | 0.96 (-0.3, n=1403) | 0.91 (-0.2, n=719) | 1.02 (-0.7, n=1510) | 1.28 (-0.9, n=1406) |
| Komiža | 1.74 (+1.1, n=651) | 1.32 (-0.1, n=330) | 1.68 (+0.8, n=704) | 1.10 (-0.2, n=649) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2529) | caught 61%, false 42%, 0.21 mm (n=1234) | caught 90%, false 64%, 0.24 mm (n=2720) | caught 52%, false 55%, 0.19 mm (n=2671) |
| 0-24 h | caught 36%, false 44%, 0.29 mm (n=1012) | caught 63%, false 33%, 0.26 mm (n=494) | caught 91%, false 62%, 0.34 mm (n=1046) | caught 59%, false 48%, 0.27 mm (n=1036) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=826) | caught 61%, false 50%, 0.25 mm (n=404) | caught 93%, false 61%, 0.25 mm (n=868) | caught 51%, false 56%, 0.21 mm (n=847) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=691) | caught 33%, false 70%, 0.10 mm (n=336) | caught 72%, false 82%, 0.11 mm (n=806) | caught 12%, false 92%, 0.07 mm (n=788) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.44 mm (n=6660) | caught 45%, false 35%, 0.41 mm (n=3240) | caught 79%, false 52%, 0.44 mm (n=7185) | caught 46%, false 40%, 0.43 mm (n=7035) |
| 0-24 h | caught 39%, false 29%, 0.66 mm (n=2700) | caught 48%, false 26%, 0.60 mm (n=1320) | caught 82%, false 43%, 0.59 mm (n=2790) | caught 51%, false 30%, 0.61 mm (n=2760) |
| 25-48 h | caught 17%, false 57%, 0.42 mm (n=2220) | caught 46%, false 40%, 0.37 mm (n=1080) | caught 83%, false 53%, 0.48 mm (n=2340) | caught 46%, false 45%, 0.46 mm (n=2280) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1740) | caught 14%, false 82%, 0.17 mm (n=840) | caught 56%, false 79%, 0.18 mm (n=2055) | caught 17%, false 79%, 0.13 mm (n=1995) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.5, n=1338) | 1.76 (-0.7, n=720) | 1.78 (-1.0, n=1512) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
