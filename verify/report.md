# Forecast check

Updated 2026-12-26T20:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.98 (-0.3, n=6112) | 1.08 (-0.0, n=3119) | 2.37 (-2.0, n=6547) | 1.63 (-1.3, n=6162) |
| 0-24 h | 1.82 (-0.3, n=2378) | 0.99 (-0.2, n=1211) | 2.15 (-1.8, n=2438) | 1.33 (-1.0, n=2338) |
| 25-48 h | 2.05 (-0.4, n=2039) | 1.05 (-0.1, n=1040) | 2.41 (-2.0, n=2125) | 1.50 (-1.2, n=1995) |
| 49-72 h | 2.13 (-0.2, n=1695) | 1.24 (+0.2, n=868) | 2.62 (-2.2, n=1984) | 2.14 (-1.7, n=1829) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.93 (+1.9, n=1703) | 0.98 (+0.8, n=870) | 1.43 (-1.4, n=1823) | 1.58 (-1.3, n=1719) |
| Sinj | 1.89 (-1.2, n=210) | 1.53 (-0.7, n=108) | 3.25 (-3.2, n=227) | 1.67 (-0.8, n=208) |
| Makarska | 3.13 (-3.1, n=1703) | 1.16 (-0.4, n=870) | 4.82 (-4.8, n=1823) | 2.23 (-2.2, n=1719) |
| Hvar | 0.99 (-0.3, n=1702) | 0.95 (-0.3, n=869) | 1.08 (-0.8, n=1821) | 1.30 (-0.9, n=1718) |
| Komiža | 1.78 (+1.2, n=794) | 1.30 (-0.2, n=402) | 1.68 (+0.7, n=853) | 1.11 (-0.1, n=798) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.15 mm (n=3127) | caught 61%, false 42%, 0.17 mm (n=1534) | caught 90%, false 64%, 0.20 mm (n=3342) | caught 52%, false 55%, 0.16 mm (n=3295) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1210) | caught 63%, false 33%, 0.22 mm (n=594) | caught 91%, false 62%, 0.28 mm (n=1242) | caught 59%, false 48%, 0.23 mm (n=1236) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=1026) | caught 61%, false 50%, 0.20 mm (n=504) | caught 93%, false 61%, 0.20 mm (n=1068) | caught 51%, false 56%, 0.17 mm (n=1047) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=891) | caught 33%, false 70%, 0.07 mm (n=436) | caught 72%, false 82%, 0.08 mm (n=1032) | caught 12%, false 92%, 0.05 mm (n=1012) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.36 mm (n=8155) | caught 45%, false 35%, 0.33 mm (n=3990) | caught 79%, false 52%, 0.36 mm (n=8740) | caught 46%, false 41%, 0.35 mm (n=8595) |
| 0-24 h | caught 39%, false 29%, 0.56 mm (n=3195) | caught 48%, false 26%, 0.50 mm (n=1570) | caught 82%, false 43%, 0.50 mm (n=3280) | caught 51%, false 31%, 0.52 mm (n=3260) |
| 25-48 h | caught 17%, false 57%, 0.35 mm (n=2720) | caught 46%, false 40%, 0.30 mm (n=1330) | caught 83%, false 53%, 0.40 mm (n=2840) | caught 46%, false 46%, 0.38 mm (n=2780) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2240) | caught 14%, false 82%, 0.13 mm (n=1090) | caught 56%, false 79%, 0.14 mm (n=2620) | caught 17%, false 79%, 0.10 mm (n=2555) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.12 (-0.9, n=1612) | 1.92 (-0.9, n=870) | 2.12 (-1.5, n=1823) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
