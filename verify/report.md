# Forecast check

Updated 2026-12-26T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=6068) | 1.08 (-0.0, n=3095) | 2.37 (-2.0, n=6503) | 1.63 (-1.3, n=6114) |
| 0-24 h | 1.82 (-0.3, n=2366) | 1.00 (-0.2, n=1203) | 2.14 (-1.8, n=2430) | 1.33 (-1.1, n=2322) |
| 25-48 h | 2.04 (-0.4, n=2023) | 1.05 (-0.1, n=1032) | 2.40 (-2.0, n=2109) | 1.51 (-1.2, n=1979) |
| 49-72 h | 2.13 (-0.2, n=1679) | 1.24 (+0.2, n=860) | 2.62 (-2.2, n=1964) | 2.14 (-1.7, n=1813) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.92 (+1.9, n=1692) | 0.98 (+0.8, n=864) | 1.41 (-1.4, n=1812) | 1.57 (-1.3, n=1707) |
| Sinj | 1.89 (-1.2, n=210) | 1.53 (-0.7, n=108) | 3.25 (-3.2, n=227) | 1.67 (-0.8, n=208) |
| Makarska | 3.14 (-3.1, n=1692) | 1.15 (-0.4, n=864) | 4.82 (-4.8, n=1812) | 2.24 (-2.2, n=1707) |
| Hvar | 0.99 (-0.3, n=1691) | 0.95 (-0.3, n=863) | 1.09 (-0.8, n=1810) | 1.31 (-0.9, n=1706) |
| Komiža | 1.77 (+1.2, n=783) | 1.32 (-0.2, n=396) | 1.69 (+0.7, n=842) | 1.10 (-0.1, n=786) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3105) | caught 61%, false 42%, 0.17 mm (n=1522) | caught 90%, false 64%, 0.20 mm (n=3320) | caught 52%, false 55%, 0.16 mm (n=3271) |
| 0-24 h | caught 36%, false 44%, 0.25 mm (n=1204) | caught 63%, false 33%, 0.22 mm (n=590) | caught 91%, false 62%, 0.28 mm (n=1238) | caught 59%, false 48%, 0.23 mm (n=1228) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=1018) | caught 61%, false 50%, 0.21 mm (n=500) | caught 93%, false 61%, 0.20 mm (n=1060) | caught 51%, false 56%, 0.17 mm (n=1039) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=883) | caught 33%, false 70%, 0.07 mm (n=432) | caught 72%, false 82%, 0.08 mm (n=1022) | caught 12%, false 92%, 0.05 mm (n=1004) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.36 mm (n=8100) | caught 45%, false 35%, 0.34 mm (n=3960) | caught 79%, false 52%, 0.36 mm (n=8685) | caught 46%, false 41%, 0.35 mm (n=8535) |
| 0-24 h | caught 39%, false 29%, 0.56 mm (n=3180) | caught 48%, false 26%, 0.51 mm (n=1560) | caught 82%, false 43%, 0.50 mm (n=3270) | caught 51%, false 31%, 0.52 mm (n=3240) |
| 25-48 h | caught 17%, false 57%, 0.35 mm (n=2700) | caught 46%, false 40%, 0.30 mm (n=1320) | caught 83%, false 53%, 0.40 mm (n=2820) | caught 46%, false 46%, 0.38 mm (n=2760) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2220) | caught 14%, false 82%, 0.13 mm (n=1080) | caught 56%, false 79%, 0.14 mm (n=2595) | caught 17%, false 79%, 0.10 mm (n=2535) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.8, n=1602) | 1.92 (-0.9, n=864) | 2.13 (-1.5, n=1812) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
