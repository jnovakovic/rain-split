# Forecast check

Updated 2026-12-26T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.99 (-0.3, n=6212) | 1.08 (-0.0, n=3167) | 2.40 (-2.0, n=6668) | 1.63 (-1.3, n=6258) |
| 0-24 h | 1.83 (-0.3, n=2414) | 1.00 (-0.1, n=1227) | 2.17 (-1.8, n=2487) | 1.32 (-1.0, n=2370) |
| 25-48 h | 2.06 (-0.4, n=2071) | 1.05 (-0.0, n=1056) | 2.43 (-2.0, n=2157) | 1.50 (-1.2, n=2027) |
| 49-72 h | 2.14 (-0.2, n=1727) | 1.24 (+0.2, n=884) | 2.65 (-2.2, n=2024) | 2.14 (-1.7, n=1861) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.95 (+1.9, n=1728) | 0.97 (+0.8, n=882) | 1.46 (-1.4, n=1854) | 1.58 (-1.3, n=1743) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.44 (-3.4, n=240) | 1.65 (-0.8, n=220) |
| Makarska | 3.12 (-3.1, n=1728) | 1.16 (-0.4, n=882) | 4.84 (-4.8, n=1854) | 2.21 (-2.2, n=1743) |
| Hvar | 0.99 (-0.3, n=1727) | 0.96 (-0.3, n=881) | 1.08 (-0.7, n=1852) | 1.30 (-0.9, n=1742) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.7, n=868) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3177) | caught 61%, false 42%, 0.17 mm (n=1558) | caught 90%, false 64%, 0.19 mm (n=3404) | caught 52%, false 55%, 0.15 mm (n=3343) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1228) | caught 63%, false 33%, 0.21 mm (n=602) | caught 91%, false 62%, 0.28 mm (n=1268) | caught 59%, false 48%, 0.22 mm (n=1252) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1042) | caught 61%, false 50%, 0.20 mm (n=512) | caught 93%, false 61%, 0.20 mm (n=1084) | caught 51%, false 56%, 0.17 mm (n=1063) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=907) | caught 33%, false 70%, 0.07 mm (n=444) | caught 72%, false 82%, 0.08 mm (n=1052) | caught 12%, false 92%, 0.05 mm (n=1028) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.35 mm (n=8280) | caught 45%, false 35%, 0.33 mm (n=4050) | caught 79%, false 52%, 0.35 mm (n=8895) | caught 46%, false 41%, 0.34 mm (n=8715) |
| 0-24 h | caught 39%, false 29%, 0.55 mm (n=3240) | caught 48%, false 26%, 0.50 mm (n=1590) | caught 82%, false 43%, 0.49 mm (n=3345) | caught 51%, false 31%, 0.51 mm (n=3300) |
| 25-48 h | caught 17%, false 57%, 0.34 mm (n=2760) | caught 46%, false 40%, 0.30 mm (n=1350) | caught 83%, false 53%, 0.39 mm (n=2880) | caught 46%, false 46%, 0.37 mm (n=2820) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2280) | caught 14%, false 82%, 0.13 mm (n=1110) | caught 56%, false 79%, 0.14 mm (n=2670) | caught 17%, false 79%, 0.10 mm (n=2595) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.14 (-0.9, n=1635) | 1.95 (-0.9, n=882) | 2.13 (-1.5, n=1854) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
