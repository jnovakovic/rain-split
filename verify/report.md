# Forecast check

Updated 2026-12-23T20:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.87 (-0.3, n=3080) | 1.13 (+0.4, n=1601) | 1.87 (-1.4, n=3374) | 1.39 (-1.0, n=3000) |
| 0-24 h | 1.63 (-0.2, n=1370) | 0.99 (+0.1, n=705) | 1.70 (-1.3, n=1416) | 1.19 (-0.9, n=1326) |
| 25-48 h | 1.97 (-0.5, n=1027) | 1.05 (+0.3, n=534) | 1.91 (-1.4, n=1113) | 1.43 (-1.0, n=983) |
| 49-72 h | 2.21 (-0.0, n=683) | 1.52 (+1.0, n=362) | 2.08 (-1.4, n=845) | 1.71 (-1.0, n=691) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=852) | 1.30 (+1.3, n=444) | 0.86 (-0.8, n=934) | 0.98 (-0.5, n=831) |
| Sinj | 1.59 (-1.2, n=114) | 1.14 (-0.4, n=60) | 2.58 (-2.6, n=124) | 1.47 (-0.7, n=109) |
| Makarska | 2.78 (-2.8, n=852) | 1.15 (-0.0, n=444) | 3.74 (-3.7, n=934) | 1.94 (-1.9, n=831) |
| Hvar | 0.98 (-0.4, n=851) | 0.84 (+0.0, n=443) | 0.91 (-0.5, n=932) | 1.28 (-1.0, n=830) |
| Komiža | 1.94 (+1.2, n=411) | 1.36 (+0.3, n=210) | 1.85 (+1.0, n=450) | 1.28 (-0.1, n=399) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.32 mm (n=1425) | caught 61%, false 40%, 0.38 mm (n=682) | caught 90%, false 64%, 0.41 mm (n=1564) | caught 52%, false 55%, 0.34 mm (n=1519) |
| 0-24 h | caught 36%, false 44%, 0.46 mm (n=644) | caught 63%, false 30%, 0.41 mm (n=310) | caught 91%, false 61%, 0.52 mm (n=670) | caught 59%, false 48%, 0.42 mm (n=668) |
| 25-48 h | caught 10%, false 72%, 0.31 mm (n=458) | caught 61%, false 50%, 0.47 mm (n=220) | caught 93%, false 60%, 0.43 mm (n=500) | caught 51%, false 56%, 0.37 mm (n=479) |
| 49-72 h | caught 11%, false 60%, 0.08 mm (n=323) | caught 33%, false 70%, 0.21 mm (n=152) | caught 72%, false 82%, 0.21 mm (n=394) | caught 12%, false 91%, 0.14 mm (n=372) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.73 mm (n=3900) | caught 50%, false 35%, 0.70 mm (n=1860) | caught 87%, false 52%, 0.71 mm (n=4295) | caught 51%, false 40%, 0.70 mm (n=4155) |
| 0-24 h | caught 41%, false 29%, 0.99 mm (n=1780) | caught 51%, false 25%, 0.90 mm (n=860) | caught 85%, false 42%, 0.87 mm (n=1850) | caught 54%, false 30%, 0.91 mm (n=1840) |
| 25-48 h | caught 19%, false 57%, 0.71 mm (n=1300) | caught 54%, false 40%, 0.63 mm (n=620) | caught 90%, false 53%, 0.77 mm (n=1420) | caught 51%, false 45%, 0.75 mm (n=1360) |
| 49-72 h | caught 10%, false 80%, 0.22 mm (n=820) | caught 25%, false 82%, 0.35 mm (n=380) | caught 82%, false 78%, 0.33 mm (n=1025) | caught 28%, false 78%, 0.24 mm (n=955) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.84 (-0.1, n=832) | 1.66 (-0.2, n=444) | 1.75 (-1.0, n=934) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
