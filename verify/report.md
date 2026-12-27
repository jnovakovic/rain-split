# Forecast check

Updated 2026-12-27T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=7144) | 1.14 (+0.1, n=3635) | 2.46 (-2.0, n=7623) | 1.60 (-1.2, n=7236) |
| 0-24 h | 1.97 (-0.2, n=2722) | 1.06 (-0.0, n=1383) | 2.24 (-1.8, n=2782) | 1.31 (-1.0, n=2682) |
| 25-48 h | 2.13 (-0.2, n=2383) | 1.11 (+0.1, n=1212) | 2.49 (-2.0, n=2469) | 1.46 (-1.1, n=2339) |
| 49-72 h | 2.23 (+0.0, n=2039) | 1.28 (+0.3, n=1040) | 2.70 (-2.2, n=2372) | 2.10 (-1.6, n=2215) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.2, n=1991) | 0.97 (+0.7, n=1014) | 1.59 (-1.5, n=2123) | 1.52 (-1.2, n=2019) |
| Sinj | 2.14 (-1.1, n=246) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=265) | 1.92 (-0.6, n=245) |
| Makarska | 3.12 (-3.1, n=1991) | 1.25 (-0.3, n=1014) | 4.88 (-4.9, n=2123) | 2.18 (-2.2, n=2019) |
| Hvar | 1.06 (-0.1, n=1990) | 1.03 (-0.1, n=1013) | 1.12 (-0.6, n=2121) | 1.27 (-0.8, n=2018) |
| Komiža | 1.93 (+1.4, n=926) | 1.31 (-0.1, n=468) | 1.79 (+0.7, n=991) | 1.13 (-0.0, n=935) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.12 mm (n=3703) | caught 61%, false 42%, 0.14 mm (n=1822) | caught 90%, false 64%, 0.17 mm (n=3942) | caught 52%, false 55%, 0.13 mm (n=3895) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1402) | caught 63%, false 33%, 0.19 mm (n=690) | caught 91%, false 62%, 0.25 mm (n=1434) | caught 59%, false 48%, 0.20 mm (n=1428) |
| 25-48 h | caught 10%, false 73%, 0.11 mm (n=1218) | caught 61%, false 50%, 0.17 mm (n=600) | caught 93%, false 61%, 0.17 mm (n=1260) | caught 51%, false 56%, 0.14 mm (n=1239) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1083) | caught 33%, false 70%, 0.06 mm (n=532) | caught 72%, false 82%, 0.07 mm (n=1248) | caught 12%, false 92%, 0.04 mm (n=1228) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.31 mm (n=9595) | caught 44%, false 35%, 0.28 mm (n=4710) | caught 79%, false 52%, 0.31 mm (n=10240) | caught 46%, false 41%, 0.30 mm (n=10095) |
| 0-24 h | caught 38%, false 29%, 0.49 mm (n=3675) | caught 48%, false 26%, 0.44 mm (n=1810) | caught 82%, false 43%, 0.44 mm (n=3760) | caught 51%, false 31%, 0.45 mm (n=3740) |
| 25-48 h | caught 17%, false 57%, 0.29 mm (n=3200) | caught 46%, false 40%, 0.26 mm (n=1570) | caught 82%, false 53%, 0.34 mm (n=3320) | caught 45%, false 46%, 0.32 mm (n=3260) |
| 49-72 h | caught 6%, false 80%, 0.07 mm (n=2720) | caught 13%, false 82%, 0.11 mm (n=1330) | caught 54%, false 79%, 0.12 mm (n=3160) | caught 17%, false 79%, 0.08 mm (n=3095) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.01 (-0.9, n=1876) | 1.86 (-1.0, n=1014) | 1.94 (-1.4, n=2123) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
