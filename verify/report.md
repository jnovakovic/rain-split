# Forecast check

Updated 2026-12-22T14:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.60 (-0.3, n=1743) | 1.08 (+0.2, n=935) | 1.63 (-1.3, n=1988) | 1.25 (-0.7, n=1616) |
| 0-24 h | 1.35 (-0.3, n=921) | 0.97 (-0.0, n=483) | 1.51 (-1.3, n=977) | 1.12 (-0.8, n=882) |
| 25-48 h | 1.76 (-0.5, n=583) | 1.01 (+0.2, n=312) | 1.65 (-1.3, n=669) | 1.32 (-0.8, n=539) |
| 49-72 h | 2.21 (-0.1, n=239) | 1.59 (+0.9, n=140) | 1.94 (-1.5, n=342) | 1.67 (-0.1, n=195) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.52 (+1.5, n=479) | 1.35 (+1.3, n=258) | 0.79 (-0.7, n=548) | 0.93 (-0.2, n=444) |
| Sinj | 1.68 (-1.7, n=65) | 0.94 (-0.9, n=36) | 2.87 (-2.9, n=74) | 1.21 (-1.1, n=60) |
| Makarska | 2.50 (-2.5, n=479) | 1.15 (-0.3, n=258) | 3.37 (-3.4, n=548) | 1.83 (-1.8, n=444) |
| Hvar | 0.89 (-0.3, n=478) | 0.75 (-0.1, n=257) | 0.77 (-0.5, n=546) | 1.01 (-0.4, n=443) |
| Komiža | 1.38 (+0.5, n=242) | 1.07 (-0.3, n=126) | 1.23 (+0.4, n=272) | 1.24 (-0.1, n=225) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 39%, 0.74 mm (n=533) | caught 63%, false 30%, 0.78 mm (n=240) | caught 92%, false 52%, 0.80 mm (n=639) | caught 56%, false 48%, 0.73 mm (n=591) |
| 0-24 h | caught 37%, false 33%, 0.78 mm (n=339) | caught 64%, false 25%, 0.61 mm (n=158) | caught 93%, false 53%, 0.79 mm (n=378) | caught 61%, false 44%, 0.69 mm (n=364) |
| 25-48 h | caught 7%, false 69%, 0.73 mm (n=154) | caught 63%, false 39%, 1.11 mm (n=68) | caught 94%, false 45%, 0.87 mm (n=196) | caught 52%, false 49%, 0.84 mm (n=175) |
| 49-72 h | caught 0%, false 100%, 0.46 mm (n=40) | caught 40%, false 50%, 1.06 mm (n=14) | caught 83%, false 68%, 0.63 mm (n=65) | caught 15%, false 88%, 0.67 mm (n=52) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 38%, 1.40 mm (n=2035) | caught 51%, false 31%, 1.35 mm (n=930) | caught 87%, false 44%, 1.24 mm (n=2365) | caught 52%, false 38%, 1.31 mm (n=2220) |
| 0-24 h | caught 41%, false 29%, 1.53 mm (n=1155) | caught 51%, false 24%, 1.40 mm (n=550) | caught 86%, false 36%, 1.27 mm (n=1240) | caught 54%, false 30%, 1.37 mm (n=1220) |
| 25-48 h | caught 19%, false 57%, 1.35 mm (n=680) | caught 55%, false 38%, 1.25 mm (n=310) | caught 91%, false 46%, 1.33 mm (n=800) | caught 52%, false 45%, 1.38 mm (n=740) |
| 49-72 h | caught 11%, false 77%, 0.86 mm (n=200) | caught 27%, false 68%, 1.47 mm (n=70) | caught 87%, false 69%, 0.92 mm (n=325) | caught 29%, false 67%, 0.82 mm (n=260) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.10 (+0.1, n=479) | 2.00 (-0.0, n=258) | 2.23 (-1.4, n=548) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
