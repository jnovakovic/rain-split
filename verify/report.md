# Forecast check

Updated 2026-12-27T23:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=7280) | 1.14 (+0.1, n=3701) | 2.46 (-2.0, n=7777) | 1.61 (-1.2, n=7371) |
| 0-24 h | 1.97 (-0.2, n=2770) | 1.06 (-0.0, n=1405) | 2.24 (-1.8, n=2840) | 1.32 (-1.0, n=2726) |
| 25-48 h | 2.13 (-0.2, n=2427) | 1.12 (+0.1, n=1234) | 2.49 (-2.0, n=2513) | 1.45 (-1.1, n=2383) |
| 49-72 h | 2.22 (+0.0, n=2083) | 1.28 (+0.3, n=1062) | 2.69 (-2.2, n=2424) | 2.12 (-1.6, n=2262) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.19 (+2.2, n=2028) | 0.96 (+0.7, n=1032) | 1.59 (-1.5, n=2165) | 1.53 (-1.3, n=2056) |
| Sinj | 2.21 (-1.2, n=258) | 1.86 (-0.6, n=132) | 3.53 (-3.5, n=278) | 2.01 (-0.7, n=257) |
| Makarska | 3.09 (-3.1, n=2028) | 1.26 (-0.3, n=1032) | 4.87 (-4.9, n=2165) | 2.17 (-2.1, n=2056) |
| Hvar | 1.06 (-0.1, n=2027) | 1.03 (-0.1, n=1031) | 1.11 (-0.6, n=2163) | 1.28 (-0.8, n=2055) |
| Komiža | 1.93 (+1.4, n=939) | 1.31 (-0.1, n=474) | 1.78 (+0.7, n=1006) | 1.14 (-0.1, n=947) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3777) | caught 61%, false 42%, 0.14 mm (n=1858) | caught 90%, false 64%, 0.16 mm (n=4026) | caught 52%, false 55%, 0.13 mm (n=3969) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1428) | caught 63%, false 33%, 0.18 mm (n=702) | caught 91%, false 62%, 0.24 mm (n=1466) | caught 59%, false 48%, 0.19 mm (n=1452) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1242) | caught 61%, false 50%, 0.17 mm (n=612) | caught 93%, false 61%, 0.17 mm (n=1284) | caught 51%, false 56%, 0.14 mm (n=1263) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1107) | caught 33%, false 70%, 0.06 mm (n=544) | caught 72%, false 82%, 0.07 mm (n=1276) | caught 12%, false 92%, 0.04 mm (n=1254) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.30 mm (n=9780) | caught 44%, false 35%, 0.28 mm (n=4800) | caught 78%, false 52%, 0.30 mm (n=10450) | caught 45%, false 41%, 0.29 mm (n=10280) |
| 0-24 h | caught 38%, false 29%, 0.48 mm (n=3740) | caught 48%, false 26%, 0.43 mm (n=1840) | caught 81%, false 43%, 0.43 mm (n=3840) | caught 50%, false 31%, 0.44 mm (n=3800) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3260) | caught 45%, false 40%, 0.25 mm (n=1600) | caught 81%, false 53%, 0.33 mm (n=3380) | caught 45%, false 46%, 0.32 mm (n=3320) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2780) | caught 12%, false 82%, 0.11 mm (n=1360) | caught 52%, false 79%, 0.11 mm (n=3230) | caught 16%, false 79%, 0.08 mm (n=3160) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.9, n=1910) | 1.84 (-0.9, n=1032) | 1.92 (-1.3, n=2165) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
