# Forecast check

Updated 2026-12-21T16:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.19 (-0.2, n=880) | 0.95 (-0.2, n=486) | 1.46 (-1.2, n=1075) | 1.04 (-0.9, n=781) |
| 0-24 h | 1.06 (-0.1, n=606) | 0.93 (-0.2, n=323) | 1.48 (-1.3, n=680) | 0.98 (-0.8, n=562) |
| 25-48 h | 1.47 (-0.4, n=263) | 0.97 (-0.1, n=152) | 1.44 (-1.1, n=349) | 1.18 (-1.0, n=219) |
| 49-72 h | 2.09 (-1.3, n=11) | 1.21 (-0.3, n=11) | 1.39 (-1.0, n=46) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=243) | 1.28 (+1.3, n=135) | 0.65 (-0.5, n=297) | 0.73 (-0.6, n=216) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 1.84 (-1.8, n=243) | 1.05 (-0.9, n=135) | 3.46 (-3.5, n=297) | 1.95 (-1.9, n=216) |
| Hvar | 0.54 (-0.2, n=242) | 0.56 (-0.4, n=134) | 0.51 (-0.3, n=295) | 0.58 (-0.4, n=215) |
| Komiža | 0.66 (+0.2, n=119) | 0.94 (-0.8, n=63) | 0.69 (+0.4, n=147) | 0.83 (-0.3, n=106) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 22%, 0.73 mm (n=318) | caught 63%, false 25%, 0.75 mm (n=138) | caught 93%, false 44%, 0.89 mm (n=406) | caught 61%, false 36%, 0.72 mm (n=363) |
| 0-24 h | caught 37%, false 22%, 0.72 mm (n=252) | caught 62%, false 27%, 0.67 mm (n=114) | caught 94%, false 51%, 0.84 mm (n=295) | caught 60%, false 41%, 0.68 mm (n=276) |
| 25-48 h | caught 6%, false 25%, 0.75 mm (n=66) | caught 65%, false 19%, 1.10 mm (n=24) | caught 92%, false 26%, 1.03 mm (n=108) | caught 62%, false 23%, 0.85 mm (n=87) |
| 49-72 h | – | – | caught 100%, false 0%, 0.58 mm (n=3) | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 38%, false 13%, 1.80 mm (n=960) | caught 59%, false 17%, 1.75 mm (n=420) | caught 87%, false 22%, 1.53 mm (n=1200) | caught 58%, false 19%, 1.68 mm (n=1080) |
| 0-24 h | caught 41%, false 13%, 1.74 mm (n=720) | caught 55%, false 16%, 1.79 mm (n=330) | caught 85%, false 22%, 1.42 mm (n=825) | caught 56%, false 19%, 1.59 mm (n=780) |
| 25-48 h | caught 27%, false 10%, 1.96 mm (n=240) | caught 77%, false 20%, 1.60 mm (n=90) | caught 90%, false 20%, 1.82 mm (n=360) | caught 63%, false 18%, 1.91 mm (n=300) |
| 49-72 h | – | – | caught 100%, false 67%, 0.53 mm (n=15) | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.33 (-0.2, n=243) | 2.25 (-0.5, n=135) | 2.96 (-2.1, n=297) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
