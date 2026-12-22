# Forecast check

Updated 2026-12-22T20:32Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.70 (-0.4, n=2048) | 1.05 (+0.2, n=1085) | 1.72 (-1.3, n=2298) | 1.36 (-0.9, n=1926) |
| 0-24 h | 1.44 (-0.3, n=1026) | 0.95 (+0.0, n=533) | 1.56 (-1.3, n=1072) | 1.19 (-0.9, n=982) |
| 25-48 h | 1.82 (-0.6, n=683) | 0.97 (+0.2, n=362) | 1.73 (-1.3, n=769) | 1.39 (-1.0, n=639) |
| 49-72 h | 2.22 (-0.2, n=339) | 1.49 (+0.8, n=190) | 2.05 (-1.5, n=457) | 1.83 (-0.7, n=305) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.56 (+1.5, n=564) | 1.29 (+1.3, n=300) | 0.85 (-0.7, n=634) | 1.01 (-0.4, n=531) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.89 (-2.9, n=86) | 1.22 (-1.2, n=72) |
| Makarska | 2.72 (-2.7, n=564) | 1.10 (-0.2, n=300) | 3.49 (-3.5, n=634) | 1.95 (-1.9, n=531) |
| Hvar | 0.88 (-0.3, n=563) | 0.77 (-0.1, n=299) | 0.81 (-0.6, n=632) | 1.18 (-0.7, n=530) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.38 (+0.6, n=312) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 25%, false 39%, 0.64 mm (n=618) | caught 60%, false 30%, 0.66 mm (n=282) | caught 90%, false 54%, 0.72 mm (n=725) | caught 53%, false 49%, 0.64 mm (n=678) |
| 0-24 h | caught 36%, false 33%, 0.72 mm (n=368) | caught 63%, false 25%, 0.56 mm (n=172) | caught 91%, false 54%, 0.74 mm (n=404) | caught 59%, false 44%, 0.64 mm (n=392) |
| 25-48 h | caught 7%, false 69%, 0.62 mm (n=182) | caught 59%, false 39%, 0.93 mm (n=82) | caught 92%, false 49%, 0.78 mm (n=224) | caught 50%, false 49%, 0.72 mm (n=203) |
| 49-72 h | caught 0%, false 100%, 0.27 mm (n=68) | caught 29%, false 50%, 0.54 mm (n=28) | caught 68%, false 74%, 0.47 mm (n=97) | caught 11%, false 92%, 0.46 mm (n=83) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.16 mm (n=2460) | caught 50%, false 32%, 1.11 mm (n=1140) | caught 87%, false 49%, 1.08 mm (n=2795) | caught 51%, false 39%, 1.10 mm (n=2655) |
| 0-24 h | caught 41%, false 29%, 1.36 mm (n=1300) | caught 51%, false 24%, 1.24 mm (n=620) | caught 85%, false 40%, 1.16 mm (n=1370) | caught 54%, false 30%, 1.23 mm (n=1360) |
| 25-48 h | caught 19%, false 57%, 1.12 mm (n=820) | caught 54%, false 39%, 1.02 mm (n=380) | caught 90%, false 51%, 1.16 mm (n=940) | caught 51%, false 45%, 1.16 mm (n=880) |
| 49-72 h | caught 10%, false 79%, 0.53 mm (n=340) | caught 25%, false 71%, 0.74 mm (n=140) | caught 82%, false 75%, 0.67 mm (n=485) | caught 28%, false 73%, 0.54 mm (n=415) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (+0.1, n=562) | 1.83 (+0.0, n=300) | 2.01 (-1.2, n=634) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
