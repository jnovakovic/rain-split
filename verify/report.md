# Forecast check

Updated 2026-12-25T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.92 (-0.3, n=4220) | 1.09 (+0.2, n=2171) | 2.13 (-1.7, n=4582) | 1.50 (-1.1, n=4188) |
| 0-24 h | 1.72 (-0.2, n=1750) | 0.99 (+0.0, n=895) | 1.91 (-1.5, n=1817) | 1.22 (-1.0, n=1706) |
| 25-48 h | 1.99 (-0.5, n=1407) | 1.03 (+0.2, n=724) | 2.17 (-1.7, n=1493) | 1.43 (-1.1, n=1363) |
| 49-72 h | 2.15 (-0.2, n=1063) | 1.34 (+0.6, n=552) | 2.41 (-1.8, n=1272) | 2.00 (-1.4, n=1119) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1176) | 1.11 (+1.1, n=606) | 1.04 (-1.0, n=1276) | 1.29 (-0.9, n=1169) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.82 (-2.8, n=164) | 1.83 (-0.7, n=146) |
| Makarska | 2.90 (-2.9, n=1176) | 1.12 (-0.2, n=606) | 4.34 (-4.3, n=1276) | 2.01 (-2.0, n=1169) |
| Hvar | 0.97 (-0.5, n=1175) | 0.87 (-0.2, n=605) | 1.05 (-0.7, n=1274) | 1.30 (-1.0, n=1168) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=592) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.22 mm (n=2073) | caught 61%, false 42%, 0.26 mm (n=1006) | caught 90%, false 64%, 0.29 mm (n=2248) | caught 52%, false 55%, 0.23 mm (n=2195) |
| 0-24 h | caught 36%, false 44%, 0.34 mm (n=860) | caught 63%, false 33%, 0.31 mm (n=418) | caught 91%, false 62%, 0.39 mm (n=896) | caught 59%, false 48%, 0.32 mm (n=884) |
| 25-48 h | caught 10%, false 73%, 0.21 mm (n=674) | caught 61%, false 50%, 0.31 mm (n=328) | caught 93%, false 61%, 0.30 mm (n=716) | caught 51%, false 56%, 0.26 mm (n=695) |
| 49-72 h | caught 11%, false 60%, 0.05 mm (n=539) | caught 33%, false 70%, 0.12 mm (n=260) | caught 72%, false 82%, 0.13 mm (n=636) | caught 12%, false 92%, 0.08 mm (n=616) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.53 mm (n=5520) | caught 45%, false 35%, 0.50 mm (n=2670) | caught 80%, false 52%, 0.52 mm (n=6005) | caught 46%, false 40%, 0.51 mm (n=5845) |
| 0-24 h | caught 39%, false 29%, 0.77 mm (n=2320) | caught 48%, false 26%, 0.70 mm (n=1130) | caught 83%, false 43%, 0.68 mm (n=2415) | caught 51%, false 30%, 0.71 mm (n=2380) |
| 25-48 h | caught 17%, false 57%, 0.51 mm (n=1840) | caught 46%, false 40%, 0.45 mm (n=890) | caught 83%, false 53%, 0.57 mm (n=1960) | caught 46%, false 45%, 0.55 mm (n=1900) |
| 49-72 h | caught 6%, false 80%, 0.15 mm (n=1360) | caught 14%, false 82%, 0.22 mm (n=650) | caught 56%, false 78%, 0.23 mm (n=1630) | caught 17%, false 79%, 0.17 mm (n=1565) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.3, n=1129) | 1.74 (-0.5, n=606) | 1.78 (-1.0, n=1276) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
