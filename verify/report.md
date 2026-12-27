# Forecast check

Updated 2026-12-27T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.03 (-0.2, n=6464) | 1.10 (+0.0, n=3293) | 2.45 (-2.0, n=6929) | 1.61 (-1.3, n=6522) |
| 0-24 h | 1.88 (-0.2, n=2498) | 1.01 (-0.1, n=1269) | 2.21 (-1.8, n=2571) | 1.31 (-1.0, n=2454) |
| 25-48 h | 2.08 (-0.4, n=2155) | 1.07 (+0.0, n=1098) | 2.49 (-2.1, n=2241) | 1.48 (-1.2, n=2111) |
| 49-72 h | 2.17 (-0.1, n=1811) | 1.25 (+0.2, n=926) | 2.70 (-2.2, n=2117) | 2.13 (-1.7, n=1957) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.07 (+2.0, n=1812) | 0.96 (+0.8, n=924) | 1.57 (-1.5, n=1940) | 1.58 (-1.3, n=1831) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.45 (-3.4, n=241) | 1.65 (-0.8, n=220) |
| Makarska | 3.12 (-3.1, n=1812) | 1.19 (-0.3, n=924) | 4.91 (-4.9, n=1940) | 2.18 (-2.2, n=1831) |
| Hvar | 1.00 (-0.2, n=1811) | 1.00 (-0.2, n=923) | 1.08 (-0.7, n=1938) | 1.27 (-0.9, n=1830) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.8, n=870) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3345) | caught 61%, false 42%, 0.16 mm (n=1642) | caught 90%, false 64%, 0.18 mm (n=3576) | caught 52%, false 55%, 0.15 mm (n=3519) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1284) | caught 63%, false 33%, 0.20 mm (n=630) | caught 91%, false 62%, 0.27 mm (n=1322) | caught 59%, false 48%, 0.21 mm (n=1308) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1098) | caught 61%, false 50%, 0.19 mm (n=540) | caught 93%, false 61%, 0.19 mm (n=1140) | caught 51%, false 56%, 0.16 mm (n=1119) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=963) | caught 33%, false 70%, 0.07 mm (n=472) | caught 72%, false 82%, 0.08 mm (n=1114) | caught 12%, false 92%, 0.05 mm (n=1092) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.34 mm (n=8700) | caught 45%, false 35%, 0.31 mm (n=4260) | caught 79%, false 52%, 0.34 mm (n=9325) | caught 46%, false 41%, 0.33 mm (n=9155) |
| 0-24 h | caught 39%, false 29%, 0.53 mm (n=3380) | caught 48%, false 26%, 0.47 mm (n=1660) | caught 82%, false 43%, 0.47 mm (n=3480) | caught 51%, false 31%, 0.49 mm (n=3440) |
| 25-48 h | caught 17%, false 57%, 0.32 mm (n=2900) | caught 46%, false 40%, 0.28 mm (n=1420) | caught 83%, false 53%, 0.37 mm (n=3020) | caught 46%, false 46%, 0.35 mm (n=2960) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2420) | caught 14%, false 82%, 0.12 mm (n=1180) | caught 56%, false 79%, 0.13 mm (n=2825) | caught 17%, false 79%, 0.09 mm (n=2755) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.9, n=1712) | 1.96 (-1.0, n=924) | 2.06 (-1.5, n=1940) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
