# Forecast check

Updated 2026-12-23T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.80 (-0.4, n=2300) | 1.06 (+0.3, n=1211) | 1.77 (-1.4, n=2592) | 1.39 (-1.0, n=2187) |
| 0-24 h | 1.54 (-0.3, n=1110) | 0.94 (+0.0, n=575) | 1.62 (-1.3, n=1186) | 1.21 (-0.9, n=1066) |
| 25-48 h | 1.92 (-0.6, n=767) | 0.96 (+0.3, n=404) | 1.79 (-1.4, n=853) | 1.41 (-1.0, n=723) |
| 49-72 h | 2.28 (-0.1, n=423) | 1.52 (+1.0, n=232) | 2.05 (-1.6, n=553) | 1.82 (-0.9, n=398) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.77 (+1.7, n=648) | 1.30 (+1.3, n=342) | 0.87 (-0.8, n=729) | 0.97 (-0.3, n=618) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=89) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=648) | 1.10 (-0.1, n=342) | 3.64 (-3.6, n=729) | 2.00 (-2.0, n=618) |
| Hvar | 0.92 (-0.3, n=647) | 0.78 (+0.0, n=341) | 0.81 (-0.5, n=727) | 1.29 (-0.9, n=617) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.41 (+0.7, n=318) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.45 mm (n=1017) | caught 61%, false 40%, 0.55 mm (n=478) | caught 90%, false 64%, 0.56 mm (n=1154) | caught 52%, false 55%, 0.47 mm (n=1093) |
| 0-24 h | caught 36%, false 44%, 0.58 mm (n=508) | caught 63%, false 30%, 0.52 mm (n=242) | caught 91%, false 61%, 0.64 mm (n=548) | caught 59%, false 48%, 0.53 mm (n=532) |
| 25-48 h | caught 10%, false 72%, 0.43 mm (n=322) | caught 61%, false 50%, 0.68 mm (n=152) | caught 93%, false 60%, 0.59 mm (n=364) | caught 51%, false 56%, 0.52 mm (n=343) |
| 49-72 h | caught 11%, false 60%, 0.13 mm (n=187) | caught 33%, false 70%, 0.39 mm (n=84) | caught 72%, false 82%, 0.35 mm (n=242) | caught 12%, false 91%, 0.24 mm (n=218) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.99 mm (n=2880) | caught 50%, false 34%, 0.95 mm (n=1350) | caught 87%, false 51%, 0.93 mm (n=3270) | caught 51%, false 40%, 0.94 mm (n=3090) |
| 0-24 h | caught 41%, false 29%, 1.23 mm (n=1440) | caught 51%, false 25%, 1.12 mm (n=690) | caught 85%, false 42%, 1.04 mm (n=1545) | caught 54%, false 30%, 1.11 mm (n=1500) |
| 25-48 h | caught 19%, false 57%, 0.96 mm (n=960) | caught 54%, false 40%, 0.87 mm (n=450) | caught 90%, false 53%, 1.01 mm (n=1080) | caught 51%, false 45%, 1.00 mm (n=1020) |
| 49-72 h | caught 10%, false 80%, 0.37 mm (n=480) | caught 25%, false 79%, 0.58 mm (n=210) | caught 82%, false 77%, 0.52 mm (n=645) | caught 28%, false 76%, 0.40 mm (n=570) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.86 (+0.1, n=642) | 1.74 (-0.0, n=342) | 1.88 (-1.1, n=729) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
