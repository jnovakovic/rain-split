# Forecast check

Updated 2026-12-24T21:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.90 (-0.3, n=4112) | 1.10 (+0.2, n=2117) | 2.10 (-1.6, n=4450) | 1.48 (-1.1, n=4074) |
| 0-24 h | 1.70 (-0.2, n=1714) | 0.99 (+0.0, n=877) | 1.88 (-1.5, n=1760) | 1.22 (-1.0, n=1670) |
| 25-48 h | 1.97 (-0.4, n=1371) | 1.04 (+0.2, n=706) | 2.13 (-1.7, n=1457) | 1.43 (-1.1, n=1327) |
| 49-72 h | 2.13 (-0.2, n=1027) | 1.36 (+0.6, n=534) | 2.37 (-1.8, n=1233) | 1.96 (-1.4, n=1077) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=1140) | 1.12 (+1.1, n=588) | 0.98 (-0.9, n=1234) | 1.28 (-0.9, n=1131) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.81 (-2.8, n=162) | 1.83 (-0.7, n=146) |
| Makarska | 2.84 (-2.8, n=1140) | 1.13 (-0.1, n=588) | 4.25 (-4.3, n=1234) | 1.95 (-1.9, n=1131) |
| Hvar | 0.97 (-0.5, n=1139) | 0.88 (-0.2, n=587) | 1.07 (-0.8, n=1232) | 1.32 (-1.1, n=1130) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.88 (+0.9, n=588) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.23 mm (n=2001) | caught 61%, false 41%, 0.27 mm (n=970) | caught 90%, false 64%, 0.30 mm (n=2164) | caught 52%, false 55%, 0.24 mm (n=2119) |
| 0-24 h | caught 36%, false 44%, 0.35 mm (n=836) | caught 63%, false 32%, 0.32 mm (n=406) | caught 91%, false 61%, 0.41 mm (n=862) | caught 59%, false 48%, 0.33 mm (n=860) |
| 25-48 h | caught 10%, false 73%, 0.22 mm (n=650) | caught 61%, false 50%, 0.33 mm (n=316) | caught 93%, false 61%, 0.31 mm (n=692) | caught 51%, false 56%, 0.27 mm (n=671) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=515) | caught 33%, false 70%, 0.13 mm (n=248) | caught 72%, false 82%, 0.14 mm (n=610) | caught 12%, false 92%, 0.09 mm (n=588) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.55 mm (n=5340) | caught 45%, false 35%, 0.52 mm (n=2580) | caught 80%, false 52%, 0.54 mm (n=5795) | caught 46%, false 40%, 0.53 mm (n=5655) |
| 0-24 h | caught 39%, false 29%, 0.79 mm (n=2260) | caught 48%, false 25%, 0.72 mm (n=1100) | caught 83%, false 42%, 0.70 mm (n=2330) | caught 51%, false 30%, 0.73 mm (n=2320) |
| 25-48 h | caught 17%, false 57%, 0.53 mm (n=1780) | caught 46%, false 40%, 0.47 mm (n=860) | caught 83%, false 53%, 0.59 mm (n=1900) | caught 46%, false 45%, 0.57 mm (n=1840) |
| 49-72 h | caught 6%, false 80%, 0.16 mm (n=1300) | caught 14%, false 82%, 0.23 mm (n=620) | caught 56%, false 78%, 0.23 mm (n=1565) | caught 17%, false 78%, 0.17 mm (n=1495) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.3, n=1096) | 1.74 (-0.4, n=588) | 1.79 (-1.1, n=1234) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
