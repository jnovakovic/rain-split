# Forecast check

Updated 2026-12-29T20:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.13 (-0.0, n=9263) | 1.19 (+0.2, n=4697) | 2.47 (-1.9, n=9830) | 1.60 (-1.1, n=9444) |
| 0-24 h | 2.04 (-0.1, n=3434) | 1.12 (+0.0, n=1737) | 2.28 (-1.7, n=3480) | 1.32 (-0.9, n=3390) |
| 25-48 h | 2.14 (-0.1, n=3091) | 1.18 (+0.2, n=1566) | 2.49 (-1.9, n=3177) | 1.44 (-1.0, n=3047) |
| 49-72 h | 2.24 (+0.1, n=2738) | 1.31 (+0.3, n=1394) | 2.66 (-2.0, n=3173) | 2.09 (-1.6, n=3007) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.26 (+2.2, n=2578) | 0.94 (+0.6, n=1308) | 1.69 (-1.6, n=2734) | 1.61 (-1.4, n=2631) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=352) | 2.25 (-0.2, n=331) |
| Makarska | 3.01 (-3.0, n=2578) | 1.32 (-0.1, n=1308) | 4.59 (-4.6, n=2734) | 2.07 (-2.0, n=2631) |
| Hvar | 1.12 (+0.0, n=2577) | 1.10 (+0.1, n=1307) | 1.25 (-0.5, n=2732) | 1.25 (-0.8, n=2630) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.98 (+0.8, n=1278) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=4881) | caught 61%, false 42%, 0.11 mm (n=2410) | caught 90%, false 64%, 0.13 mm (n=5164) | caught 52%, false 55%, 0.10 mm (n=5119) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1796) | caught 63%, false 33%, 0.14 mm (n=886) | caught 91%, false 62%, 0.19 mm (n=1822) | caught 59%, false 48%, 0.15 mm (n=1820) |
| 25-48 h | caught 10%, false 73%, 0.09 mm (n=1610) | caught 61%, false 50%, 0.13 mm (n=796) | caught 93%, false 61%, 0.13 mm (n=1652) | caught 51%, false 56%, 0.11 mm (n=1631) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1475) | caught 33%, false 70%, 0.04 mm (n=728) | caught 72%, false 82%, 0.05 mm (n=1690) | caught 12%, false 92%, 0.03 mm (n=1668) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=12540) | caught 44%, false 35%, 0.22 mm (n=6180) | caught 78%, false 52%, 0.24 mm (n=13295) | caught 45%, false 41%, 0.23 mm (n=13155) |
| 0-24 h | caught 38%, false 29%, 0.38 mm (n=4660) | caught 48%, false 26%, 0.34 mm (n=2300) | caught 81%, false 43%, 0.35 mm (n=4730) | caught 50%, false 31%, 0.36 mm (n=4720) |
| 25-48 h | caught 17%, false 57%, 0.23 mm (n=4180) | caught 45%, false 40%, 0.20 mm (n=2060) | caught 81%, false 53%, 0.26 mm (n=4300) | caught 45%, false 46%, 0.25 mm (n=4240) |
| 49-72 h | caught 6%, false 80%, 0.06 mm (n=3700) | caught 12%, false 82%, 0.08 mm (n=1820) | caught 52%, false 79%, 0.09 mm (n=4265) | caught 16%, false 79%, 0.06 mm (n=4195) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.9, n=2416) | 1.80 (-1.0, n=1308) | 1.80 (-1.3, n=2734) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
