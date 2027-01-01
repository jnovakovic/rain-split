# Forecast check

Updated 2027-01-01T02:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11468) | 1.18 (+0.2, n=5807) | 2.38 (-1.8, n=12156) | 1.58 (-1.2, n=11756) |
| 0-24 h | 2.03 (-0.1, n=4171) | 1.12 (+0.1, n=2107) | 2.25 (-1.7, n=4233) | 1.30 (-0.9, n=4130) |
| 25-48 h | 2.12 (-0.1, n=3831) | 1.16 (+0.2, n=1936) | 2.40 (-1.8, n=3917) | 1.42 (-1.0, n=3787) |
| 49-72 h | 2.20 (+0.0, n=3466) | 1.26 (+0.3, n=1764) | 2.50 (-1.9, n=4006) | 2.04 (-1.6, n=3839) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.24 (+2.2, n=3209) | 0.98 (+0.7, n=1626) | 1.60 (-1.5, n=3398) | 1.47 (-1.2, n=3294) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=430) | 2.29 (-0.0, n=405) |
| Makarska | 3.08 (-3.0, n=3209) | 1.37 (-0.1, n=1626) | 4.48 (-4.5, n=3398) | 2.14 (-2.1, n=3294) |
| Hvar | 1.08 (-0.1, n=3184) | 1.01 (+0.0, n=1613) | 1.20 (-0.5, n=3372) | 1.27 (-0.8, n=3268) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1558) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 30%, false 65%, 0.08 mm (n=6151) | caught 63%, false 56%, 0.10 mm (n=3046) | caught 91%, false 77%, 0.17 mm (n=6492) | caught 53%, false 64%, 0.09 mm (n=6445) |
| 0-24 h | caught 38%, false 53%, 0.14 mm (n=2218) | caught 64%, false 41%, 0.13 mm (n=1098) | caught 91%, false 71%, 0.20 mm (n=2250) | caught 58%, false 51%, 0.13 mm (n=2244) |
| 25-48 h | caught 15%, false 78%, 0.08 mm (n=2034) | caught 65%, false 61%, 0.11 mm (n=1008) | caught 93%, false 75%, 0.18 mm (n=2076) | caught 51%, false 62%, 0.09 mm (n=2055) |
| 49-72 h | caught 30%, false 83%, 0.02 mm (n=1899) | caught 46%, false 83%, 0.05 mm (n=940) | caught 79%, false 91%, 0.12 mm (n=2166) | caught 25%, false 93%, 0.05 mm (n=2146) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 33%, false 37%, 0.21 mm (n=15715) | caught 40%, false 38%, 0.19 mm (n=7770) | caught 77%, false 56%, 0.23 mm (n=16615) | caught 45%, false 44%, 0.20 mm (n=16470) |
| 0-24 h | caught 39%, false 29%, 0.33 mm (n=5715) | caught 44%, false 28%, 0.30 mm (n=2830) | caught 80%, false 47%, 0.31 mm (n=5800) | caught 49%, false 33%, 0.31 mm (n=5780) |
| 25-48 h | caught 25%, false 48%, 0.20 mm (n=5240) | caught 41%, false 43%, 0.17 mm (n=2590) | caught 79%, false 55%, 0.26 mm (n=5360) | caught 45%, false 46%, 0.22 mm (n=5300) |
| 49-72 h | caught 27%, false 47%, 0.06 mm (n=4760) | caught 27%, false 61%, 0.09 mm (n=2350) | caught 66%, false 72%, 0.12 mm (n=5455) | caught 37%, false 62%, 0.08 mm (n=5390) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2998) | 1.83 (-0.9, n=1626) | 1.87 (-1.3, n=3398) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
