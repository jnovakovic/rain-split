# Forecast check

Updated 2026-12-26T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=5321) | 1.07 (+0.1, n=2723) | 2.27 (-1.8, n=5724) | 1.61 (-1.3, n=5337) |
| 0-24 h | 1.79 (-0.3, n=2115) | 0.98 (-0.1, n=1079) | 2.05 (-1.7, n=2176) | 1.32 (-1.1, n=2074) |
| 25-48 h | 2.03 (-0.5, n=1775) | 1.03 (+0.0, n=908) | 2.32 (-1.9, n=1861) | 1.51 (-1.2, n=1731) |
| 49-72 h | 2.14 (-0.2, n=1431) | 1.24 (+0.3, n=736) | 2.52 (-2.0, n=1687) | 2.11 (-1.6, n=1532) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1487) | 1.02 (+0.9, n=762) | 1.31 (-1.3, n=1598) | 1.49 (-1.2, n=1494) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=202) | 1.80 (-0.9, n=183) |
| Makarska | 3.11 (-3.1, n=1487) | 1.12 (-0.3, n=762) | 4.65 (-4.6, n=1598) | 2.22 (-2.2, n=1494) |
| Hvar | 0.98 (-0.3, n=1486) | 0.90 (-0.2, n=761) | 1.01 (-0.7, n=1596) | 1.32 (-0.9, n=1493) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=730) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.17 mm (n=2695) | caught 61%, false 42%, 0.20 mm (n=1318) | caught 90%, false 64%, 0.23 mm (n=2892) | caught 52%, false 55%, 0.18 mm (n=2845) |
| 0-24 h | caught 36%, false 44%, 0.28 mm (n=1066) | caught 63%, false 33%, 0.25 mm (n=522) | caught 91%, false 62%, 0.32 mm (n=1098) | caught 59%, false 48%, 0.26 mm (n=1092) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=882) | caught 61%, false 50%, 0.24 mm (n=432) | caught 93%, false 61%, 0.24 mm (n=924) | caught 51%, false 56%, 0.20 mm (n=903) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=747) | caught 33%, false 70%, 0.09 mm (n=364) | caught 72%, false 82%, 0.10 mm (n=870) | caught 12%, false 92%, 0.06 mm (n=850) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.41 mm (n=7075) | caught 45%, false 35%, 0.39 mm (n=3450) | caught 79%, false 52%, 0.41 mm (n=7615) | caught 46%, false 41%, 0.40 mm (n=7470) |
| 0-24 h | caught 39%, false 29%, 0.63 mm (n=2835) | caught 48%, false 26%, 0.57 mm (n=1390) | caught 82%, false 43%, 0.56 mm (n=2920) | caught 51%, false 31%, 0.58 mm (n=2900) |
| 25-48 h | caught 17%, false 57%, 0.40 mm (n=2360) | caught 46%, false 40%, 0.35 mm (n=1150) | caught 83%, false 53%, 0.45 mm (n=2480) | caught 46%, false 46%, 0.43 mm (n=2420) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1880) | caught 14%, false 82%, 0.16 mm (n=910) | caught 56%, false 79%, 0.17 mm (n=2215) | caught 17%, false 79%, 0.12 mm (n=2150) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.05 (-0.7, n=1414) | 1.87 (-0.8, n=762) | 1.87 (-1.2, n=1598) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
