# Forecast check

Updated 2027-01-02T04:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=12563) | 1.16 (+0.1, n=6344) | 2.34 (-1.8, n=13314) | 1.57 (-1.2, n=12890) |
| 0-24 h | 2.02 (-0.2, n=4538) | 1.12 (+0.1, n=2280) | 2.21 (-1.6, n=4614) | 1.29 (-0.9, n=4494) |
| 25-48 h | 2.12 (-0.2, n=4195) | 1.15 (+0.1, n=2118) | 2.36 (-1.8, n=4281) | 1.41 (-1.0, n=4151) |
| 49-72 h | 2.20 (-0.1, n=3830) | 1.24 (+0.2, n=1946) | 2.46 (-1.9, n=4419) | 2.03 (-1.6, n=4245) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.17 (+2.1, n=3522) | 0.95 (+0.7, n=1779) | 1.56 (-1.5, n=3729) | 1.43 (-1.2, n=3618) |
| Sinj | 2.32 (-0.6, n=437) | 2.13 (+0.2, n=222) | 3.29 (-2.4, n=469) | 2.22 (-0.1, n=442) |
| Makarska | 3.17 (-3.1, n=3522) | 1.35 (-0.1, n=1779) | 4.41 (-4.4, n=3729) | 2.18 (-2.1, n=3618) |
| Hvar | 1.08 (-0.1, n=3497) | 1.02 (+0.0, n=1766) | 1.19 (-0.4, n=3702) | 1.25 (-0.8, n=3592) |
| Komiža | 1.82 (+1.4, n=1585) | 1.28 (-0.1, n=798) | 1.76 (+0.7, n=1685) | 1.07 (-0.1, n=1620) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.09 mm (n=6777) | caught 66%, false 54%, 0.11 mm (n=3352) | caught 92%, false 76%, 0.18 mm (n=7154) | caught 57%, false 63%, 0.10 mm (n=7093) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2428) | caught 65%, false 42%, 0.14 mm (n=1196) | caught 92%, false 72%, 0.22 mm (n=2468) | caught 60%, false 51%, 0.13 mm (n=2452) |
| 25-48 h | caught 25%, false 67%, 0.08 mm (n=2242) | caught 67%, false 59%, 0.12 mm (n=1112) | caught 94%, false 74%, 0.19 mm (n=2284) | caught 55%, false 59%, 0.10 mm (n=2263) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=2107) | caught 67%, false 73%, 0.06 mm (n=1044) | caught 86%, false 87%, 0.13 mm (n=2402) | caught 48%, false 84%, 0.06 mm (n=2378) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 37%, 0.20 mm (n=17280) | caught 41%, false 39%, 0.19 mm (n=8535) | caught 76%, false 57%, 0.23 mm (n=18270) | caught 46%, false 44%, 0.20 mm (n=18090) |
| 0-24 h | caught 38%, false 29%, 0.32 mm (n=6240) | caught 44%, false 29%, 0.30 mm (n=3075) | caught 79%, false 49%, 0.31 mm (n=6345) | caught 49%, false 33%, 0.30 mm (n=6300) |
| 25-48 h | caught 26%, false 45%, 0.20 mm (n=5760) | caught 41%, false 42%, 0.17 mm (n=2850) | caught 79%, false 57%, 0.25 mm (n=5880) | caught 46%, false 45%, 0.21 mm (n=5820) |
| 49-72 h | caught 33%, false 46%, 0.08 mm (n=5280) | caught 31%, false 57%, 0.09 mm (n=2610) | caught 68%, false 70%, 0.13 mm (n=6045) | caught 42%, false 60%, 0.09 mm (n=5970) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.5, n=3285) | 1.77 (-0.9, n=1779) | 1.81 (-1.2, n=3729) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
