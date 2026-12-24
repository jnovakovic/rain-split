# Forecast check

Updated 2026-12-24T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.92 (-0.3, n=3807) | 1.13 (+0.3, n=1967) | 2.05 (-1.6, n=4140) | 1.46 (-1.1, n=3764) |
| 0-24 h | 1.70 (-0.2, n=1609) | 1.00 (+0.1, n=827) | 1.85 (-1.4, n=1665) | 1.23 (-1.0, n=1570) |
| 25-48 h | 2.00 (-0.4, n=1271) | 1.06 (+0.3, n=656) | 2.08 (-1.6, n=1357) | 1.43 (-1.1, n=1227) |
| 49-72 h | 2.18 (-0.1, n=927) | 1.42 (+0.7, n=484) | 2.32 (-1.7, n=1118) | 1.88 (-1.3, n=967) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.89 (+1.9, n=1055) | 1.18 (+1.2, n=546) | 0.93 (-0.9, n=1148) | 1.20 (-0.8, n=1044) |
| Sinj | 1.78 (-0.8, n=137) | 1.38 (-0.1, n=72) | 2.54 (-2.5, n=150) | 1.61 (-0.4, n=134) |
| Makarska | 2.82 (-2.8, n=1055) | 1.14 (-0.1, n=546) | 4.15 (-4.2, n=1148) | 1.92 (-1.9, n=1044) |
| Hvar | 1.03 (-0.5, n=1054) | 0.88 (-0.1, n=545) | 1.07 (-0.7, n=1146) | 1.35 (-1.1, n=1043) |
| Komiža | 1.99 (+1.2, n=506) | 1.41 (+0.2, n=258) | 1.94 (+0.9, n=548) | 1.24 (-0.1, n=499) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.25 mm (n=1831) | caught 61%, false 40%, 0.30 mm (n=886) | caught 90%, false 64%, 0.33 mm (n=1992) | caught 52%, false 55%, 0.26 mm (n=1945) |
| 0-24 h | caught 36%, false 44%, 0.38 mm (n=778) | caught 63%, false 30%, 0.34 mm (n=378) | caught 91%, false 61%, 0.43 mm (n=810) | caught 59%, false 48%, 0.35 mm (n=804) |
| 25-48 h | caught 10%, false 72%, 0.24 mm (n=594) | caught 61%, false 50%, 0.36 mm (n=288) | caught 93%, false 60%, 0.34 mm (n=636) | caught 51%, false 56%, 0.29 mm (n=615) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=459) | caught 33%, false 70%, 0.15 mm (n=220) | caught 72%, false 82%, 0.15 mm (n=546) | caught 12%, false 91%, 0.10 mm (n=526) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.58 mm (n=4915) | caught 50%, false 35%, 0.55 mm (n=2370) | caught 87%, false 52%, 0.57 mm (n=5365) | caught 51%, false 40%, 0.56 mm (n=5220) |
| 0-24 h | caught 41%, false 29%, 0.83 mm (n=2115) | caught 51%, false 25%, 0.75 mm (n=1030) | caught 85%, false 42%, 0.73 mm (n=2200) | caught 54%, false 30%, 0.76 mm (n=2180) |
| 25-48 h | caught 19%, false 57%, 0.56 mm (n=1640) | caught 54%, false 40%, 0.49 mm (n=790) | caught 90%, false 53%, 0.62 mm (n=1760) | caught 51%, false 45%, 0.60 mm (n=1700) |
| 49-72 h | caught 10%, false 80%, 0.16 mm (n=1160) | caught 25%, false 82%, 0.24 mm (n=550) | caught 82%, false 78%, 0.24 mm (n=1405) | caught 28%, false 78%, 0.17 mm (n=1340) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.4, n=1018) | 1.74 (-0.4, n=546) | 1.78 (-1.1, n=1148) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
