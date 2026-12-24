# Forecast check

Updated 2026-12-24T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.2, n=3464) | 1.10 (+0.4, n=1793) | 1.99 (-1.5, n=3789) | 1.45 (-1.0, n=3404) |
| 0-24 h | 1.70 (-0.2, n=1498) | 0.97 (+0.1, n=769) | 1.80 (-1.4, n=1563) | 1.23 (-0.9, n=1454) |
| 25-48 h | 2.02 (-0.4, n=1155) | 1.03 (+0.4, n=598) | 2.02 (-1.5, n=1241) | 1.45 (-1.1, n=1111) |
| 49-72 h | 2.24 (-0.0, n=811) | 1.42 (+0.9, n=426) | 2.26 (-1.6, n=985) | 1.86 (-1.2, n=839) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.97 (+1.9, n=972) | 1.23 (+1.2, n=504) | 0.90 (-0.8, n=1062) | 1.15 (-0.7, n=957) |
| Sinj | 1.81 (-0.7, n=126) | 1.42 (-0.0, n=66) | 2.47 (-2.5, n=138) | 1.67 (-0.3, n=122) |
| Makarska | 2.83 (-2.8, n=972) | 1.08 (+0.0, n=504) | 4.07 (-4.1, n=1062) | 1.90 (-1.9, n=957) |
| Hvar | 0.96 (-0.4, n=971) | 0.82 (-0.0, n=503) | 0.96 (-0.6, n=1060) | 1.36 (-1.1, n=956) |
| Komiža | 2.02 (+1.3, n=423) | 1.39 (+0.3, n=216) | 1.93 (+1.1, n=467) | 1.28 (-0.0, n=412) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 50%, 0.28 mm (n=1665) | caught 61%, false 40%, 0.33 mm (n=802) | caught 90%, false 64%, 0.36 mm (n=1820) | caught 52%, false 55%, 0.29 mm (n=1771) |
| 0-24 h | caught 36%, false 44%, 0.41 mm (n=724) | caught 63%, false 30%, 0.36 mm (n=350) | caught 91%, false 61%, 0.46 mm (n=758) | caught 59%, false 48%, 0.38 mm (n=748) |
| 25-48 h | caught 10%, false 72%, 0.26 mm (n=538) | caught 61%, false 50%, 0.40 mm (n=260) | caught 93%, false 60%, 0.37 mm (n=580) | caught 51%, false 56%, 0.32 mm (n=559) |
| 49-72 h | caught 11%, false 60%, 0.06 mm (n=403) | caught 33%, false 70%, 0.17 mm (n=192) | caught 72%, false 82%, 0.18 mm (n=482) | caught 12%, false 91%, 0.11 mm (n=464) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 39%, 0.64 mm (n=4500) | caught 50%, false 35%, 0.60 mm (n=2160) | caught 87%, false 52%, 0.62 mm (n=4935) | caught 51%, false 40%, 0.61 mm (n=4785) |
| 0-24 h | caught 41%, false 29%, 0.89 mm (n=1980) | caught 51%, false 25%, 0.81 mm (n=960) | caught 85%, false 42%, 0.78 mm (n=2070) | caught 54%, false 30%, 0.82 mm (n=2040) |
| 25-48 h | caught 19%, false 57%, 0.61 mm (n=1500) | caught 54%, false 40%, 0.54 mm (n=720) | caught 90%, false 53%, 0.68 mm (n=1620) | caught 51%, false 45%, 0.66 mm (n=1560) |
| 49-72 h | caught 10%, false 80%, 0.18 mm (n=1020) | caught 25%, false 82%, 0.28 mm (n=480) | caught 82%, false 78%, 0.27 mm (n=1245) | caught 28%, false 78%, 0.19 mm (n=1185) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.92 (-0.3, n=942) | 1.71 (-0.3, n=504) | 1.76 (-1.0, n=1062) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
