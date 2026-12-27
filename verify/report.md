# Forecast check

Updated 2026-12-27T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.02 (-0.2, n=6428) | 1.10 (+0.0, n=3275) | 2.44 (-2.0, n=6896) | 1.61 (-1.3, n=6483) |
| 0-24 h | 1.87 (-0.2, n=2486) | 1.01 (-0.1, n=1263) | 2.20 (-1.8, n=2562) | 1.31 (-1.0, n=2442) |
| 25-48 h | 2.08 (-0.4, n=2143) | 1.07 (+0.0, n=1092) | 2.48 (-2.1, n=2229) | 1.48 (-1.2, n=2099) |
| 49-72 h | 2.17 (-0.1, n=1799) | 1.25 (+0.2, n=920) | 2.69 (-2.2, n=2105) | 2.14 (-1.7, n=1942) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.05 (+2.0, n=1800) | 0.96 (+0.8, n=918) | 1.55 (-1.5, n=1929) | 1.58 (-1.3, n=1818) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.45 (-3.4, n=241) | 1.65 (-0.8, n=220) |
| Makarska | 3.12 (-3.1, n=1800) | 1.19 (-0.3, n=918) | 4.90 (-4.9, n=1929) | 2.19 (-2.2, n=1818) |
| Hvar | 1.00 (-0.2, n=1799) | 0.99 (-0.2, n=917) | 1.08 (-0.7, n=1927) | 1.28 (-0.9, n=1817) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.8, n=870) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3321) | caught 61%, false 42%, 0.16 mm (n=1630) | caught 90%, false 64%, 0.18 mm (n=3554) | caught 52%, false 55%, 0.15 mm (n=3493) |
| 0-24 h | caught 36%, false 44%, 0.23 mm (n=1276) | caught 63%, false 33%, 0.21 mm (n=626) | caught 91%, false 62%, 0.27 mm (n=1316) | caught 59%, false 48%, 0.22 mm (n=1300) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1090) | caught 61%, false 50%, 0.19 mm (n=536) | caught 93%, false 61%, 0.19 mm (n=1132) | caught 51%, false 56%, 0.16 mm (n=1111) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=955) | caught 33%, false 70%, 0.07 mm (n=468) | caught 72%, false 82%, 0.08 mm (n=1106) | caught 12%, false 92%, 0.05 mm (n=1082) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.34 mm (n=8640) | caught 45%, false 35%, 0.32 mm (n=4230) | caught 79%, false 52%, 0.34 mm (n=9270) | caught 46%, false 41%, 0.33 mm (n=9090) |
| 0-24 h | caught 39%, false 29%, 0.53 mm (n=3360) | caught 48%, false 26%, 0.48 mm (n=1650) | caught 82%, false 43%, 0.47 mm (n=3465) | caught 51%, false 31%, 0.49 mm (n=3420) |
| 25-48 h | caught 17%, false 57%, 0.33 mm (n=2880) | caught 46%, false 40%, 0.28 mm (n=1410) | caught 83%, false 53%, 0.38 mm (n=3000) | caught 46%, false 46%, 0.36 mm (n=2940) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2400) | caught 14%, false 82%, 0.12 mm (n=1170) | caught 56%, false 79%, 0.13 mm (n=2805) | caught 17%, false 79%, 0.10 mm (n=2730) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1701) | 1.96 (-1.0, n=918) | 2.07 (-1.5, n=1929) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
