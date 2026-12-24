# Forecast check

Updated 2026-12-24T08:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.2, n=3508) | 1.10 (+0.4, n=1817) | 2.00 (-1.5, n=3833) | 1.46 (-1.0, n=3452) |
| 0-24 h | 1.70 (-0.2, n=1510) | 0.97 (+0.1, n=777) | 1.80 (-1.4, n=1571) | 1.23 (-0.9, n=1470) |
| 25-48 h | 2.03 (-0.4, n=1171) | 1.03 (+0.4, n=606) | 2.03 (-1.5, n=1257) | 1.44 (-1.1, n=1127) |
| 49-72 h | 2.25 (-0.0, n=827) | 1.42 (+0.9, n=434) | 2.28 (-1.6, n=1005) | 1.87 (-1.2, n=855) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.97 (+1.9, n=983) | 1.22 (+1.2, n=510) | 0.91 (-0.8, n=1073) | 1.18 (-0.7, n=969) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.47 (-2.5, n=138) | 1.67 (-0.3, n=122) |
| Makarska | 2.83 (-2.8, n=983) | 1.07 (+0.1, n=510) | 4.07 (-4.1, n=1073) | 1.89 (-1.9, n=969) |
| Hvar | 0.97 (-0.5, n=982) | 0.82 (-0.0, n=509) | 0.97 (-0.6, n=1071) | 1.36 (-1.1, n=968) |
| Komiža | 2.10 (+1.4, n=434) | 1.42 (+0.4, n=222) | 1.98 (+1.2, n=478) | 1.28 (-0.0, n=424) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.27 mm (n=1687) | caught 61%, false 40%, 0.32 mm (n=814) | caught 90%, false 64%, 0.35 mm (n=1842) | caught 52%, false 55%, 0.29 mm (n=1795) |
| 0-24 h | caught 36%, false 44%, 0.41 mm (n=730) | caught 63%, false 30%, 0.36 mm (n=354) | caught 91%, false 61%, 0.46 mm (n=762) | caught 59%, false 48%, 0.37 mm (n=756) |
| 25-48 h | caught 10%, false 72%, 0.26 mm (n=546) | caught 61%, false 50%, 0.39 mm (n=264) | caught 93%, false 60%, 0.36 mm (n=588) | caught 51%, false 56%, 0.32 mm (n=567) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=411) | caught 33%, false 70%, 0.17 mm (n=196) | caught 72%, false 82%, 0.17 mm (n=492) | caught 12%, false 91%, 0.11 mm (n=472) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.63 mm (n=4555) | caught 50%, false 35%, 0.59 mm (n=2190) | caught 87%, false 52%, 0.61 mm (n=4990) | caught 51%, false 40%, 0.60 mm (n=4845) |
| 0-24 h | caught 41%, false 29%, 0.88 mm (n=1995) | caught 51%, false 25%, 0.80 mm (n=970) | caught 85%, false 42%, 0.77 mm (n=2080) | caught 54%, false 30%, 0.81 mm (n=2060) |
| 25-48 h | caught 19%, false 57%, 0.60 mm (n=1520) | caught 54%, false 40%, 0.53 mm (n=730) | caught 90%, false 53%, 0.67 mm (n=1640) | caught 51%, false 45%, 0.65 mm (n=1580) |
| 49-72 h | caught 10%, false 80%, 0.17 mm (n=1040) | caught 25%, false 82%, 0.27 mm (n=490) | caught 82%, false 78%, 0.27 mm (n=1270) | caught 28%, false 78%, 0.19 mm (n=1205) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.3, n=952) | 1.74 (-0.3, n=510) | 1.78 (-1.0, n=1073) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
