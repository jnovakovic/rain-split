# Forecast check

Updated 2026-12-27T06:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.04 (-0.2, n=6500) | 1.10 (+0.0, n=3311) | 2.46 (-2.0, n=6962) | 1.61 (-1.3, n=6561) |
| 0-24 h | 1.89 (-0.2, n=2510) | 1.02 (-0.1, n=1275) | 2.21 (-1.8, n=2580) | 1.31 (-1.0, n=2466) |
| 25-48 h | 2.09 (-0.3, n=2167) | 1.07 (+0.0, n=1104) | 2.50 (-2.1, n=2253) | 1.48 (-1.1, n=2123) |
| 49-72 h | 2.18 (-0.1, n=1823) | 1.26 (+0.2, n=932) | 2.71 (-2.2, n=2129) | 2.13 (-1.7, n=1972) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.09 (+2.1, n=1824) | 0.95 (+0.8, n=930) | 1.59 (-1.5, n=1951) | 1.58 (-1.3, n=1844) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.45 (-3.4, n=241) | 1.65 (-0.8, n=220) |
| Makarska | 3.12 (-3.1, n=1824) | 1.20 (-0.3, n=930) | 4.91 (-4.9, n=1951) | 2.18 (-2.2, n=1844) |
| Hvar | 1.01 (-0.2, n=1823) | 1.01 (-0.2, n=929) | 1.08 (-0.6, n=1949) | 1.27 (-0.9, n=1843) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.8, n=870) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3369) | caught 61%, false 42%, 0.16 mm (n=1654) | caught 90%, false 64%, 0.18 mm (n=3598) | caught 52%, false 55%, 0.14 mm (n=3545) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1292) | caught 63%, false 33%, 0.20 mm (n=634) | caught 91%, false 62%, 0.26 mm (n=1328) | caught 59%, false 48%, 0.21 mm (n=1316) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1106) | caught 61%, false 50%, 0.19 mm (n=544) | caught 93%, false 61%, 0.19 mm (n=1148) | caught 51%, false 56%, 0.16 mm (n=1127) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=971) | caught 33%, false 70%, 0.07 mm (n=476) | caught 72%, false 82%, 0.08 mm (n=1122) | caught 12%, false 92%, 0.05 mm (n=1102) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.33 mm (n=8760) | caught 45%, false 35%, 0.31 mm (n=4290) | caught 79%, false 52%, 0.33 mm (n=9380) | caught 46%, false 41%, 0.32 mm (n=9220) |
| 0-24 h | caught 39%, false 29%, 0.53 mm (n=3400) | caught 48%, false 26%, 0.47 mm (n=1670) | caught 82%, false 43%, 0.47 mm (n=3495) | caught 51%, false 31%, 0.49 mm (n=3460) |
| 25-48 h | caught 17%, false 57%, 0.32 mm (n=2920) | caught 46%, false 40%, 0.28 mm (n=1430) | caught 83%, false 53%, 0.37 mm (n=3040) | caught 46%, false 46%, 0.35 mm (n=2980) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2440) | caught 14%, false 82%, 0.12 mm (n=1190) | caught 56%, false 79%, 0.13 mm (n=2845) | caught 17%, false 79%, 0.09 mm (n=2780) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.9, n=1723) | 1.95 (-1.0, n=930) | 2.05 (-1.5, n=1951) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
