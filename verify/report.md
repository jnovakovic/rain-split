# Forecast check

Updated 2026-12-24T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.91 (-0.3, n=3836) | 1.13 (+0.3, n=1979) | 2.06 (-1.6, n=4193) | 1.46 (-1.1, n=3788) |
| 0-24 h | 1.69 (-0.2, n=1622) | 1.00 (+0.1, n=831) | 1.86 (-1.4, n=1700) | 1.22 (-1.0, n=1578) |
| 25-48 h | 1.99 (-0.4, n=1279) | 1.06 (+0.3, n=660) | 2.09 (-1.6, n=1365) | 1.43 (-1.1, n=1235) |
| 49-72 h | 2.17 (-0.1, n=935) | 1.42 (+0.7, n=488) | 2.32 (-1.7, n=1128) | 1.88 (-1.3, n=975) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1068) | 1.17 (+1.2, n=552) | 0.93 (-0.9, n=1167) | 1.20 (-0.8, n=1056) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.79 (-2.8, n=1068) | 1.15 (-0.1, n=552) | 4.16 (-4.2, n=1167) | 1.91 (-1.9, n=1056) |
| Hvar | 1.03 (-0.5, n=1055) | 0.88 (-0.1, n=545) | 1.07 (-0.7, n=1153) | 1.35 (-1.1, n=1043) |
| Komiža | 1.99 (+1.2, n=507) | 1.41 (+0.2, n=258) | 1.94 (+0.9, n=555) | 1.24 (-0.1, n=499) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.25 mm (n=1857) | caught 61%, false 40%, 0.29 mm (n=898) | caught 90%, false 64%, 0.32 mm (n=2030) | caught 52%, false 55%, 0.26 mm (n=1969) |
| 0-24 h | caught 36%, false 44%, 0.38 mm (n=788) | caught 63%, false 30%, 0.33 mm (n=382) | caught 91%, false 61%, 0.42 mm (n=830) | caught 59%, false 48%, 0.35 mm (n=812) |
| 25-48 h | caught 10%, false 72%, 0.23 mm (n=602) | caught 61%, false 50%, 0.35 mm (n=292) | caught 93%, false 60%, 0.33 mm (n=644) | caught 51%, false 56%, 0.29 mm (n=623) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=467) | caught 33%, false 70%, 0.14 mm (n=224) | caught 72%, false 82%, 0.15 mm (n=556) | caught 12%, false 91%, 0.10 mm (n=534) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.58 mm (n=4980) | caught 50%, false 35%, 0.54 mm (n=2400) | caught 87%, false 52%, 0.56 mm (n=5460) | caught 51%, false 40%, 0.55 mm (n=5280) |
| 0-24 h | caught 41%, false 29%, 0.82 mm (n=2140) | caught 51%, false 25%, 0.75 mm (n=1040) | caught 85%, false 42%, 0.72 mm (n=2250) | caught 54%, false 30%, 0.76 mm (n=2200) |
| 25-48 h | caught 19%, false 57%, 0.55 mm (n=1660) | caught 54%, false 40%, 0.49 mm (n=800) | caught 90%, false 53%, 0.62 mm (n=1780) | caught 51%, false 45%, 0.59 mm (n=1720) |
| 49-72 h | caught 10%, false 80%, 0.15 mm (n=1180) | caught 25%, false 82%, 0.24 mm (n=560) | caught 82%, false 78%, 0.24 mm (n=1430) | caught 28%, false 78%, 0.17 mm (n=1360) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.3, n=1030) | 1.73 (-0.4, n=552) | 1.76 (-1.1, n=1167) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
