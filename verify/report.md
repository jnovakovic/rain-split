# Forecast check

Updated 2026-12-23T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.85 (-0.3, n=2972) | 1.12 (+0.4, n=1547) | 1.83 (-1.4, n=3275) | 1.38 (-1.0, n=2892) |
| 0-24 h | 1.61 (-0.3, n=1334) | 0.98 (+0.1, n=687) | 1.68 (-1.3, n=1398) | 1.19 (-0.9, n=1290) |
| 25-48 h | 1.95 (-0.5, n=991) | 1.04 (+0.3, n=516) | 1.87 (-1.4, n=1077) | 1.42 (-1.0, n=947) |
| 49-72 h | 2.19 (-0.1, n=647) | 1.52 (+1.0, n=344) | 2.03 (-1.4, n=800) | 1.69 (-0.9, n=655) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=828) | 1.31 (+1.3, n=432) | 0.86 (-0.8, n=912) | 0.94 (-0.4, n=807) |
| Sinj | 1.54 (-1.1, n=102) | 1.10 (-0.3, n=54) | 2.43 (-2.4, n=113) | 1.31 (-0.5, n=97) |
| Makarska | 2.79 (-2.8, n=828) | 1.14 (-0.1, n=432) | 3.71 (-3.7, n=912) | 1.97 (-1.9, n=807) |
| Hvar | 0.99 (-0.4, n=827) | 0.84 (+0.0, n=431) | 0.91 (-0.6, n=910) | 1.29 (-0.9, n=806) |
| Komiža | 1.76 (+1.0, n=387) | 1.30 (+0.1, n=198) | 1.71 (+0.8, n=428) | 1.27 (-0.1, n=375) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.33 mm (n=1377) | caught 61%, false 40%, 0.40 mm (n=658) | caught 90%, false 64%, 0.43 mm (n=1520) | caught 52%, false 55%, 0.35 mm (n=1471) |
| 0-24 h | caught 36%, false 44%, 0.47 mm (n=628) | caught 63%, false 30%, 0.42 mm (n=302) | caught 91%, false 61%, 0.53 mm (n=662) | caught 59%, false 48%, 0.43 mm (n=652) |
| 25-48 h | caught 10%, false 72%, 0.32 mm (n=442) | caught 61%, false 50%, 0.49 mm (n=212) | caught 93%, false 60%, 0.44 mm (n=484) | caught 51%, false 56%, 0.39 mm (n=463) |
| 49-72 h | caught 11%, false 60%, 0.08 mm (n=307) | caught 33%, false 70%, 0.22 mm (n=144) | caught 72%, false 82%, 0.23 mm (n=374) | caught 12%, false 91%, 0.15 mm (n=356) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.76 mm (n=3780) | caught 50%, false 35%, 0.72 mm (n=1800) | caught 87%, false 52%, 0.73 mm (n=4185) | caught 51%, false 40%, 0.72 mm (n=4035) |
| 0-24 h | caught 41%, false 29%, 1.01 mm (n=1740) | caught 51%, false 25%, 0.92 mm (n=840) | caught 85%, false 42%, 0.88 mm (n=1830) | caught 54%, false 30%, 0.93 mm (n=1800) |
| 25-48 h | caught 19%, false 57%, 0.73 mm (n=1260) | caught 54%, false 40%, 0.65 mm (n=600) | caught 90%, false 53%, 0.79 mm (n=1380) | caught 51%, false 45%, 0.78 mm (n=1320) |
| 49-72 h | caught 10%, false 80%, 0.23 mm (n=780) | caught 25%, false 82%, 0.37 mm (n=360) | caught 82%, false 78%, 0.35 mm (n=975) | caught 28%, false 78%, 0.25 mm (n=915) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.81 (-0.0, n=810) | 1.66 (-0.1, n=432) | 1.74 (-1.0, n=912) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
