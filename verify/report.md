# Forecast check

Updated 2026-12-21T20:17Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.32 (-0.2, n=1042) | 0.92 (-0.0, n=576) | 1.52 (-1.2, n=1237) | 1.11 (-0.9, n=943) |
| 0-24 h | 1.15 (-0.1, n=670) | 0.90 (-0.1, n=359) | 1.50 (-1.3, n=726) | 1.03 (-0.8, n=634) |
| 25-48 h | 1.58 (-0.5, n=335) | 0.92 (+0.0, n=188) | 1.52 (-1.1, n=421) | 1.28 (-1.0, n=291) |
| 49-72 h | 2.09 (-0.5, n=37) | 1.08 (+0.4, n=29) | 1.77 (-1.1, n=90) | 1.34 (-0.6, n=18) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.38 (+1.4, n=288) | 1.25 (+1.2, n=160) | 0.72 (-0.6, n=342) | 0.71 (-0.6, n=261) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 2.18 (-2.2, n=288) | 0.96 (-0.8, n=160) | 3.48 (-3.5, n=342) | 2.05 (-2.0, n=261) |
| Hvar | 0.56 (-0.2, n=287) | 0.54 (-0.3, n=159) | 0.53 (-0.4, n=340) | 0.71 (-0.6, n=260) |
| Komiža | 1.05 (+0.7, n=146) | 0.96 (-0.5, n=78) | 0.97 (+0.7, n=174) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 25%, 0.66 mm (n=358) | caught 63%, false 28%, 0.66 mm (n=158) | caught 93%, false 47%, 0.84 mm (n=446) | caught 61%, false 39%, 0.66 mm (n=408) |
| 0-24 h | caught 37%, false 22%, 0.67 mm (n=270) | caught 62%, false 27%, 0.62 mm (n=124) | caught 94%, false 52%, 0.81 mm (n=308) | caught 60%, false 42%, 0.64 mm (n=296) |
| 25-48 h | caught 6%, false 57%, 0.63 mm (n=86) | caught 65%, false 32%, 0.79 mm (n=34) | caught 92%, false 37%, 0.95 mm (n=128) | caught 62%, false 34%, 0.74 mm (n=107) |
| 49-72 h | caught –, false –, 0.00 mm (n=2) | – | caught 100%, false 50%, 0.32 mm (n=10) | caught –, false –, 0.00 mm (n=5) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 19%, 1.58 mm (n=1160) | caught 58%, false 19%, 1.50 mm (n=520) | caught 87%, false 29%, 1.39 mm (n=1400) | caught 57%, false 23%, 1.47 mm (n=1305) |
| 0-24 h | caught 40%, false 15%, 1.60 mm (n=810) | caught 54%, false 17%, 1.61 mm (n=380) | caught 85%, false 25%, 1.35 mm (n=890) | caught 55%, false 21%, 1.45 mm (n=880) |
| 25-48 h | caught 25%, false 31%, 1.55 mm (n=340) | caught 75%, false 25%, 1.18 mm (n=140) | caught 91%, false 32%, 1.57 mm (n=460) | caught 61%, false 28%, 1.57 mm (n=400) |
| 49-72 h | caught 0%, false –, 0.84 mm (n=10) | – | caught 100%, false 67%, 0.57 mm (n=50) | caught 25%, false 67%, 0.45 mm (n=25) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.22 (-0.2, n=288) | 2.10 (-0.4, n=160) | 2.66 (-1.9, n=342) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
