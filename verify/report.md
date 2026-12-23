# Forecast check

Updated 2026-12-23T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.78 (-0.4, n=2225) | 1.06 (+0.3, n=1175) | 1.75 (-1.4, n=2496) | 1.38 (-0.9, n=2115) |
| 0-24 h | 1.51 (-0.3, n=1083) | 0.95 (+0.0, n=563) | 1.60 (-1.3, n=1144) | 1.20 (-0.9, n=1042) |
| 25-48 h | 1.89 (-0.6, n=743) | 0.97 (+0.2, n=392) | 1.76 (-1.4, n=829) | 1.41 (-1.0, n=699) |
| 49-72 h | 2.28 (-0.2, n=399) | 1.52 (+1.0, n=220) | 2.04 (-1.5, n=523) | 1.82 (-0.9, n=374) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.71 (+1.7, n=623) | 1.30 (+1.3, n=330) | 0.86 (-0.8, n=698) | 0.98 (-0.4, n=594) |
| Sinj | 1.73 (-1.7, n=78) | 0.93 (-0.9, n=42) | 2.91 (-2.9, n=88) | 1.22 (-1.2, n=72) |
| Makarska | 2.83 (-2.8, n=623) | 1.09 (-0.2, n=330) | 3.59 (-3.6, n=698) | 2.00 (-2.0, n=594) |
| Hvar | 0.90 (-0.3, n=622) | 0.79 (+0.0, n=329) | 0.80 (-0.5, n=696) | 1.25 (-0.8, n=593) |
| Komiža | 1.55 (+0.8, n=279) | 1.08 (-0.1, n=144) | 1.40 (+0.6, n=316) | 1.22 (-0.2, n=262) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.48 mm (n=967) | caught 61%, false 40%, 0.58 mm (n=454) | caught 90%, false 64%, 0.59 mm (n=1092) | caught 52%, false 55%, 0.49 mm (n=1045) |
| 0-24 h | caught 36%, false 44%, 0.60 mm (n=490) | caught 63%, false 30%, 0.54 mm (n=234) | caught 91%, false 61%, 0.67 mm (n=522) | caught 59%, false 48%, 0.54 mm (n=516) |
| 25-48 h | caught 10%, false 72%, 0.46 mm (n=306) | caught 61%, false 50%, 0.71 mm (n=144) | caught 93%, false 60%, 0.61 mm (n=348) | caught 51%, false 56%, 0.55 mm (n=327) |
| 49-72 h | caught 11%, false 60%, 0.15 mm (n=171) | caught 33%, false 70%, 0.43 mm (n=76) | caught 72%, false 82%, 0.38 mm (n=222) | caught 12%, false 91%, 0.26 mm (n=202) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 1.04 mm (n=2755) | caught 50%, false 33%, 0.99 mm (n=1290) | caught 87%, false 51%, 0.97 mm (n=3115) | caught 51%, false 40%, 0.98 mm (n=2970) |
| 0-24 h | caught 41%, false 29%, 1.26 mm (n=1395) | caught 51%, false 25%, 1.16 mm (n=670) | caught 85%, false 41%, 1.08 mm (n=1480) | caught 54%, false 30%, 1.14 mm (n=1460) |
| 25-48 h | caught 19%, false 57%, 1.00 mm (n=920) | caught 54%, false 40%, 0.91 mm (n=430) | caught 90%, false 52%, 1.05 mm (n=1040) | caught 51%, false 45%, 1.04 mm (n=980) |
| 49-72 h | caught 10%, false 79%, 0.41 mm (n=440) | caught 25%, false 76%, 0.58 mm (n=190) | caught 82%, false 77%, 0.55 mm (n=595) | caught 28%, false 76%, 0.43 mm (n=530) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (+0.1, n=617) | 1.77 (+0.0, n=330) | 1.93 (-1.1, n=698) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
