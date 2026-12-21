# Forecast check

Updated 2026-12-21T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.01 (+0.2, n=431) | 0.95 (-0.3, n=246) | 1.55 (-1.4, n=561) | 0.90 (-0.7, n=364) |
| 0-24 h | 0.97 (+0.2, n=374) | 0.94 (-0.3, n=207) | 1.57 (-1.5, n=441) | 0.91 (-0.7, n=330) |
| 25-48 h | 1.24 (+0.5, n=57) | 1.01 (-0.2, n=39) | 1.45 (-1.2, n=120) | 0.80 (-0.3, n=34) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.69 (+1.7, n=120) | 1.13 (+1.1, n=69) | 0.75 (-0.7, n=156) | 0.78 (-0.6, n=102) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=21) | 0.73 (-0.6, n=13) |
| Makarska | 1.12 (-1.1, n=120) | 1.19 (-1.1, n=69) | 3.70 (-3.7, n=156) | 1.77 (-1.8, n=102) |
| Hvar | 0.38 (+0.2, n=119) | 0.57 (-0.5, n=68) | 0.51 (-0.5, n=154) | 0.35 (-0.1, n=101) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.48 (+0.1, n=74) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 9%, false 30%, 0.34 mm (n=170) | caught 41%, false 35%, 0.32 mm (n=68) | caught 93%, false 59%, 0.56 mm (n=228) | caught 31%, false 59%, 0.38 mm (n=204) |
| 0-24 h | caught 10%, false 30%, 0.33 mm (n=160) | caught 41%, false 35%, 0.32 mm (n=68) | caught 95%, false 63%, 0.57 mm (n=196) | caught 38%, false 59%, 0.37 mm (n=184) |
| 25-48 h | caught 0%, false –, 0.59 mm (n=10) | – | caught 86%, false 31%, 0.50 mm (n=32) | caught 0%, false –, 0.50 mm (n=20) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 18%, false 21%, 1.82 mm (n=425) | caught 30%, false 17%, 1.86 mm (n=170) | caught 77%, false 25%, 1.40 mm (n=575) | caught 32%, false 27%, 1.68 mm (n=510) |
| 0-24 h | caught 19%, false 21%, 1.72 mm (n=400) | caught 30%, false 17%, 1.86 mm (n=170) | caught 78%, false 27%, 1.19 mm (n=495) | caught 35%, false 27%, 1.54 mm (n=460) |
| 25-48 h | caught 4%, false 0%, 3.40 mm (n=25) | – | caught 73%, false 9%, 2.70 mm (n=80) | caught 8%, false 0%, 3.00 mm (n=50) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.62 (-0.0, n=120) | 2.66 (-0.4, n=69) | 3.54 (-2.6, n=156) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
