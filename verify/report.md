# Forecast check

Updated 2026-12-24T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=3920) | 1.11 (+0.3, n=2021) | 2.06 (-1.6, n=4274) | 1.45 (-1.1, n=3875) |
| 0-24 h | 1.68 (-0.2, n=1650) | 1.00 (+0.1, n=845) | 1.86 (-1.4, n=1721) | 1.21 (-1.0, n=1606) |
| 25-48 h | 1.97 (-0.4, n=1307) | 1.05 (+0.2, n=674) | 2.09 (-1.6, n=1393) | 1.41 (-1.1, n=1263) |
| 49-72 h | 2.14 (-0.1, n=963) | 1.40 (+0.6, n=502) | 2.31 (-1.7, n=1160) | 1.88 (-1.3, n=1006) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1092) | 1.16 (+1.1, n=564) | 0.94 (-0.9, n=1190) | 1.22 (-0.8, n=1081) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.77 (-2.8, n=1092) | 1.13 (-0.1, n=564) | 4.15 (-4.2, n=1190) | 1.88 (-1.9, n=1081) |
| Hvar | 1.00 (-0.5, n=1091) | 0.88 (-0.2, n=563) | 1.07 (-0.7, n=1188) | 1.33 (-1.1, n=1080) |
| Komiža | 1.99 (+1.2, n=507) | 1.41 (+0.2, n=258) | 1.94 (+0.9, n=555) | 1.24 (-0.1, n=499) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.24 mm (n=1905) | caught 61%, false 40%, 0.28 mm (n=922) | caught 90%, false 64%, 0.31 mm (n=2076) | caught 52%, false 55%, 0.25 mm (n=2019) |
| 0-24 h | caught 36%, false 44%, 0.37 mm (n=804) | caught 63%, false 30%, 0.32 mm (n=390) | caught 91%, false 61%, 0.42 mm (n=842) | caught 59%, false 48%, 0.34 mm (n=828) |
| 25-48 h | caught 10%, false 72%, 0.23 mm (n=618) | caught 61%, false 50%, 0.34 mm (n=300) | caught 93%, false 60%, 0.32 mm (n=660) | caught 51%, false 56%, 0.28 mm (n=639) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=483) | caught 33%, false 70%, 0.14 mm (n=232) | caught 72%, false 82%, 0.15 mm (n=574) | caught 12%, false 91%, 0.09 mm (n=552) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.56 mm (n=5100) | caught 50%, false 35%, 0.53 mm (n=2460) | caught 87%, false 52%, 0.55 mm (n=5575) | caught 51%, false 40%, 0.54 mm (n=5405) |
| 0-24 h | caught 41%, false 29%, 0.81 mm (n=2180) | caught 51%, false 25%, 0.73 mm (n=1060) | caught 85%, false 42%, 0.71 mm (n=2280) | caught 54%, false 30%, 0.74 mm (n=2240) |
| 25-48 h | caught 19%, false 57%, 0.54 mm (n=1700) | caught 54%, false 40%, 0.48 mm (n=820) | caught 90%, false 53%, 0.60 mm (n=1820) | caught 51%, false 45%, 0.58 mm (n=1760) |
| 49-72 h | caught 10%, false 80%, 0.15 mm (n=1220) | caught 25%, false 82%, 0.23 mm (n=580) | caught 82%, false 78%, 0.23 mm (n=1475) | caught 28%, false 78%, 0.16 mm (n=1405) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.98 (-0.4, n=1052) | 1.75 (-0.4, n=564) | 1.80 (-1.1, n=1190) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
