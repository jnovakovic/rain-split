# Forecast check

Updated 2026-12-26T12:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.4, n=5768) | 1.08 (-0.0, n=2945) | 2.34 (-1.9, n=6193) | 1.65 (-1.3, n=5800) |
| 0-24 h | 1.81 (-0.3, n=2266) | 0.99 (-0.1, n=1153) | 2.12 (-1.7, n=2331) | 1.35 (-1.1, n=2222) |
| 25-48 h | 2.05 (-0.5, n=1923) | 1.05 (-0.1, n=982) | 2.38 (-2.0, n=2009) | 1.54 (-1.2, n=1879) |
| 49-72 h | 2.14 (-0.2, n=1579) | 1.26 (+0.2, n=810) | 2.58 (-2.1, n=1853) | 2.16 (-1.7, n=1699) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1608) | 0.99 (+0.8, n=822) | 1.40 (-1.4, n=1726) | 1.60 (-1.3, n=1619) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.18 (-3.2, n=215) | 1.72 (-0.9, n=196) |
| Makarska | 3.17 (-3.2, n=1608) | 1.15 (-0.4, n=822) | 4.76 (-4.8, n=1726) | 2.26 (-2.2, n=1619) |
| Hvar | 1.01 (-0.4, n=1607) | 0.96 (-0.3, n=821) | 1.07 (-0.7, n=1724) | 1.33 (-0.9, n=1618) |
| Komiža | 1.79 (+1.2, n=747) | 1.30 (-0.1, n=378) | 1.68 (+0.8, n=802) | 1.11 (-0.1, n=748) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2937) | caught 61%, false 42%, 0.18 mm (n=1438) | caught 90%, false 64%, 0.21 mm (n=3148) | caught 52%, false 55%, 0.17 mm (n=3095) |
| 0-24 h | caught 36%, false 44%, 0.26 mm (n=1148) | caught 63%, false 33%, 0.23 mm (n=562) | caught 91%, false 62%, 0.30 mm (n=1184) | caught 59%, false 48%, 0.24 mm (n=1172) |
| 25-48 h | caught 10%, false 73%, 0.15 mm (n=962) | caught 61%, false 50%, 0.22 mm (n=472) | caught 93%, false 61%, 0.22 mm (n=1004) | caught 51%, false 56%, 0.18 mm (n=983) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=827) | caught 33%, false 70%, 0.08 mm (n=404) | caught 72%, false 82%, 0.09 mm (n=960) | caught 12%, false 92%, 0.06 mm (n=940) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.38 mm (n=7680) | caught 45%, false 35%, 0.36 mm (n=3750) | caught 79%, false 52%, 0.38 mm (n=8255) | caught 46%, false 41%, 0.37 mm (n=8095) |
| 0-24 h | caught 39%, false 29%, 0.59 mm (n=3040) | caught 48%, false 26%, 0.53 mm (n=1490) | caught 82%, false 43%, 0.52 mm (n=3135) | caught 51%, false 31%, 0.55 mm (n=3100) |
| 25-48 h | caught 17%, false 57%, 0.37 mm (n=2560) | caught 46%, false 40%, 0.32 mm (n=1250) | caught 83%, false 53%, 0.42 mm (n=2680) | caught 46%, false 46%, 0.40 mm (n=2620) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2080) | caught 14%, false 82%, 0.14 mm (n=1010) | caught 56%, false 79%, 0.15 mm (n=2440) | caught 17%, false 79%, 0.11 mm (n=2375) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.08 (-0.8, n=1525) | 1.87 (-0.8, n=822) | 2.01 (-1.4, n=1726) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
