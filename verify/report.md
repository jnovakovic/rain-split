# Forecast check

Updated 2026-12-25T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.3, n=4784) | 1.07 (+0.2, n=2453) | 2.21 (-1.8, n=5161) | 1.54 (-1.2, n=4778) |
| 0-24 h | 1.76 (-0.3, n=1938) | 0.98 (-0.0, n=989) | 2.01 (-1.6, n=1999) | 1.26 (-1.0, n=1894) |
| 25-48 h | 2.01 (-0.5, n=1595) | 1.03 (+0.1, n=818) | 2.25 (-1.8, n=1681) | 1.46 (-1.1, n=1551) |
| 49-72 h | 2.14 (-0.1, n=1251) | 1.27 (+0.5, n=646) | 2.42 (-1.9, n=1481) | 2.02 (-1.5, n=1333) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.89 (+1.9, n=1332) | 1.06 (+1.0, n=684) | 1.20 (-1.1, n=1437) | 1.37 (-1.0, n=1332) |
| Sinj | 2.09 (-1.3, n=162) | 1.51 (-0.4, n=84) | 3.13 (-3.1, n=177) | 1.96 (-0.9, n=159) |
| Makarska | 3.01 (-3.0, n=1332) | 1.10 (-0.2, n=684) | 4.53 (-4.5, n=1437) | 2.13 (-2.1, n=1332) |
| Hvar | 0.98 (-0.3, n=1331) | 0.88 (-0.1, n=683) | 1.00 (-0.7, n=1435) | 1.27 (-0.8, n=1331) |
| Komiža | 1.77 (+1.1, n=627) | 1.32 (+0.0, n=318) | 1.72 (+0.9, n=675) | 1.11 (-0.2, n=624) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.19 mm (n=2385) | caught 61%, false 42%, 0.23 mm (n=1162) | caught 90%, false 64%, 0.25 mm (n=2570) | caught 52%, false 55%, 0.20 mm (n=2521) |
| 0-24 h | caught 36%, false 44%, 0.31 mm (n=964) | caught 63%, false 33%, 0.27 mm (n=470) | caught 91%, false 62%, 0.35 mm (n=998) | caught 59%, false 48%, 0.28 mm (n=988) |
| 25-48 h | caught 10%, false 73%, 0.18 mm (n=778) | caught 61%, false 50%, 0.27 mm (n=380) | caught 93%, false 61%, 0.26 mm (n=820) | caught 51%, false 56%, 0.22 mm (n=799) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=643) | caught 33%, false 70%, 0.10 mm (n=312) | caught 72%, false 82%, 0.11 mm (n=752) | caught 12%, false 92%, 0.07 mm (n=734) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.47 mm (n=6300) | caught 45%, false 35%, 0.44 mm (n=3060) | caught 79%, false 52%, 0.46 mm (n=6810) | caught 46%, false 40%, 0.45 mm (n=6660) |
| 0-24 h | caught 39%, false 29%, 0.69 mm (n=2580) | caught 48%, false 26%, 0.63 mm (n=1260) | caught 82%, false 43%, 0.61 mm (n=2670) | caught 51%, false 30%, 0.64 mm (n=2640) |
| 25-48 h | caught 17%, false 57%, 0.45 mm (n=2100) | caught 46%, false 40%, 0.39 mm (n=1020) | caught 83%, false 53%, 0.51 mm (n=2220) | caught 46%, false 45%, 0.48 mm (n=2160) |
| 49-72 h | caught 6%, false 80%, 0.13 mm (n=1620) | caught 14%, false 82%, 0.19 mm (n=780) | caught 56%, false 78%, 0.19 mm (n=1920) | caught 17%, false 79%, 0.14 mm (n=1860) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.4, n=1272) | 1.71 (-0.6, n=684) | 1.71 (-0.9, n=1437) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
