# Forecast check

Updated 2026-12-24T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.89 (-0.3, n=3884) | 1.12 (+0.3, n=2003) | 2.06 (-1.6, n=4241) | 1.45 (-1.1, n=3836) |
| 0-24 h | 1.68 (-0.2, n=1638) | 1.00 (+0.1, n=839) | 1.86 (-1.4, n=1712) | 1.22 (-1.0, n=1594) |
| 25-48 h | 1.97 (-0.4, n=1295) | 1.05 (+0.2, n=668) | 2.09 (-1.6, n=1381) | 1.42 (-1.1, n=1251) |
| 49-72 h | 2.14 (-0.1, n=951) | 1.40 (+0.7, n=496) | 2.32 (-1.7, n=1148) | 1.88 (-1.3, n=991) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.86 (+1.8, n=1080) | 1.16 (+1.2, n=558) | 0.94 (-0.9, n=1179) | 1.21 (-0.8, n=1068) |
| Sinj | 1.77 (-0.8, n=138) | 1.38 (-0.1, n=72) | 2.55 (-2.5, n=151) | 1.61 (-0.4, n=134) |
| Makarska | 2.77 (-2.8, n=1080) | 1.14 (-0.1, n=558) | 4.16 (-4.2, n=1179) | 1.89 (-1.9, n=1068) |
| Hvar | 1.01 (-0.5, n=1079) | 0.88 (-0.2, n=557) | 1.07 (-0.7, n=1177) | 1.33 (-1.1, n=1067) |
| Komiža | 1.99 (+1.2, n=507) | 1.41 (+0.2, n=258) | 1.94 (+0.9, n=555) | 1.24 (-0.1, n=499) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.25 mm (n=1881) | caught 61%, false 40%, 0.29 mm (n=910) | caught 90%, false 64%, 0.32 mm (n=2054) | caught 52%, false 55%, 0.26 mm (n=1993) |
| 0-24 h | caught 36%, false 44%, 0.37 mm (n=796) | caught 63%, false 30%, 0.33 mm (n=386) | caught 91%, false 61%, 0.42 mm (n=836) | caught 59%, false 48%, 0.34 mm (n=820) |
| 25-48 h | caught 10%, false 72%, 0.23 mm (n=610) | caught 61%, false 50%, 0.35 mm (n=296) | caught 93%, false 60%, 0.33 mm (n=652) | caught 51%, false 56%, 0.28 mm (n=631) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=475) | caught 33%, false 70%, 0.14 mm (n=228) | caught 72%, false 82%, 0.15 mm (n=566) | caught 12%, false 91%, 0.10 mm (n=542) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.57 mm (n=5040) | caught 50%, false 35%, 0.53 mm (n=2430) | caught 87%, false 52%, 0.55 mm (n=5520) | caught 51%, false 40%, 0.55 mm (n=5340) |
| 0-24 h | caught 41%, false 29%, 0.82 mm (n=2160) | caught 51%, false 25%, 0.74 mm (n=1050) | caught 85%, false 42%, 0.71 mm (n=2265) | caught 54%, false 30%, 0.75 mm (n=2220) |
| 25-48 h | caught 19%, false 57%, 0.55 mm (n=1680) | caught 54%, false 40%, 0.48 mm (n=810) | caught 90%, false 53%, 0.61 mm (n=1800) | caught 51%, false 45%, 0.59 mm (n=1740) |
| 49-72 h | caught 10%, false 80%, 0.15 mm (n=1200) | caught 25%, false 82%, 0.24 mm (n=570) | caught 82%, false 78%, 0.23 mm (n=1455) | caught 28%, false 78%, 0.17 mm (n=1380) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.3, n=1041) | 1.72 (-0.4, n=558) | 1.76 (-1.1, n=1179) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
