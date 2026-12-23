# Forecast check

Updated 2026-12-23T11:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.87 (-0.3, n=2624) | 1.11 (+0.4, n=1373) | 1.83 (-1.4, n=2921) | 1.38 (-0.9, n=2526) |
| 0-24 h | 1.61 (-0.3, n=1218) | 0.96 (+0.1, n=629) | 1.67 (-1.3, n=1287) | 1.20 (-0.9, n=1174) |
| 25-48 h | 1.97 (-0.5, n=875) | 1.01 (+0.3, n=458) | 1.86 (-1.4, n=961) | 1.40 (-1.0, n=831) |
| 49-72 h | 2.31 (-0.1, n=531) | 1.58 (+1.1, n=286) | 2.08 (-1.5, n=673) | 1.75 (-0.9, n=521) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=732) | 1.30 (+1.3, n=384) | 0.91 (-0.8, n=815) | 0.93 (-0.3, n=706) |
| Sinj | 1.68 (-1.3, n=90) | 1.03 (-0.5, n=48) | 2.69 (-2.7, n=101) | 1.31 (-0.7, n=85) |
| Makarska | 2.86 (-2.9, n=732) | 1.14 (-0.0, n=384) | 3.72 (-3.7, n=815) | 1.99 (-2.0, n=706) |
| Hvar | 0.97 (-0.4, n=731) | 0.82 (+0.0, n=383) | 0.85 (-0.5, n=813) | 1.30 (-0.9, n=705) |
| Komiža | 1.75 (+1.1, n=339) | 1.26 (+0.3, n=174) | 1.62 (+0.9, n=377) | 1.24 (-0.0, n=324) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.39 mm (n=1185) | caught 61%, false 40%, 0.47 mm (n=562) | caught 90%, false 64%, 0.49 mm (n=1326) | caught 52%, false 55%, 0.40 mm (n=1269) |
| 0-24 h | caught 36%, false 44%, 0.52 mm (n=564) | caught 63%, false 30%, 0.47 mm (n=270) | caught 91%, false 61%, 0.58 mm (n=602) | caught 59%, false 48%, 0.48 mm (n=588) |
| 25-48 h | caught 10%, false 72%, 0.37 mm (n=378) | caught 61%, false 50%, 0.57 mm (n=180) | caught 93%, false 60%, 0.51 mm (n=420) | caught 51%, false 56%, 0.45 mm (n=399) |
| 49-72 h | caught 11%, false 60%, 0.10 mm (n=243) | caught 33%, false 70%, 0.29 mm (n=112) | caught 72%, false 82%, 0.28 mm (n=304) | caught 12%, false 91%, 0.18 mm (n=282) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.87 mm (n=3300) | caught 50%, false 35%, 0.83 mm (n=1560) | caught 87%, false 52%, 0.82 mm (n=3700) | caught 51%, false 40%, 0.83 mm (n=3530) |
| 0-24 h | caught 41%, false 29%, 1.12 mm (n=1580) | caught 51%, false 25%, 1.02 mm (n=760) | caught 85%, false 42%, 0.96 mm (n=1680) | caught 54%, false 30%, 1.02 mm (n=1640) |
| 25-48 h | caught 19%, false 57%, 0.84 mm (n=1100) | caught 54%, false 40%, 0.75 mm (n=520) | caught 90%, false 53%, 0.90 mm (n=1220) | caught 51%, false 45%, 0.88 mm (n=1160) |
| 49-72 h | caught 10%, false 80%, 0.29 mm (n=620) | caught 25%, false 82%, 0.48 mm (n=280) | caught 82%, false 78%, 0.43 mm (n=800) | caught 28%, false 78%, 0.31 mm (n=730) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.87 (-0.1, n=722) | 1.71 (-0.2, n=384) | 1.80 (-1.1, n=815) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
