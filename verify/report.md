# Forecast check

Updated 2026-12-25T02:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.3, n=4328) | 1.08 (+0.2, n=2225) | 2.16 (-1.7, n=4708) | 1.51 (-1.2, n=4299) |
| 0-24 h | 1.74 (-0.2, n=1786) | 0.98 (+0.0, n=913) | 1.94 (-1.5, n=1865) | 1.23 (-1.0, n=1742) |
| 25-48 h | 2.01 (-0.4, n=1443) | 1.03 (+0.2, n=742) | 2.20 (-1.8, n=1529) | 1.43 (-1.1, n=1399) |
| 49-72 h | 2.17 (-0.1, n=1099) | 1.33 (+0.6, n=570) | 2.43 (-1.9, n=1314) | 2.03 (-1.5, n=1158) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.90 (+1.9, n=1212) | 1.10 (+1.1, n=624) | 1.10 (-1.0, n=1317) | 1.31 (-1.0, n=1206) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.84 (-2.8, n=165) | 1.83 (-0.7, n=146) |
| Makarska | 2.94 (-2.9, n=1212) | 1.10 (-0.2, n=624) | 4.40 (-4.4, n=1317) | 2.04 (-2.0, n=1206) |
| Hvar | 0.99 (-0.4, n=1211) | 0.88 (-0.1, n=623) | 1.03 (-0.7, n=1315) | 1.29 (-1.0, n=1205) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=594) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.21 mm (n=2145) | caught 61%, false 42%, 0.25 mm (n=1042) | caught 90%, false 64%, 0.28 mm (n=2330) | caught 52%, false 55%, 0.23 mm (n=2269) |
| 0-24 h | caught 36%, false 44%, 0.33 mm (n=884) | caught 63%, false 33%, 0.30 mm (n=430) | caught 91%, false 62%, 0.38 mm (n=926) | caught 59%, false 48%, 0.31 mm (n=908) |
| 25-48 h | caught 10%, false 73%, 0.20 mm (n=698) | caught 61%, false 50%, 0.30 mm (n=340) | caught 93%, false 61%, 0.29 mm (n=740) | caught 51%, false 56%, 0.25 mm (n=719) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=563) | caught 33%, false 70%, 0.12 mm (n=272) | caught 72%, false 82%, 0.13 mm (n=664) | caught 12%, false 92%, 0.08 mm (n=642) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.51 mm (n=5700) | caught 45%, false 35%, 0.48 mm (n=2760) | caught 79%, false 52%, 0.50 mm (n=6210) | caught 46%, false 40%, 0.50 mm (n=6030) |
| 0-24 h | caught 39%, false 29%, 0.75 mm (n=2380) | caught 48%, false 26%, 0.68 mm (n=1160) | caught 82%, false 43%, 0.66 mm (n=2490) | caught 51%, false 30%, 0.69 mm (n=2440) |
| 25-48 h | caught 17%, false 57%, 0.50 mm (n=1900) | caught 46%, false 40%, 0.44 mm (n=920) | caught 83%, false 53%, 0.56 mm (n=2020) | caught 46%, false 45%, 0.53 mm (n=1960) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1420) | caught 14%, false 82%, 0.21 mm (n=680) | caught 56%, false 78%, 0.22 mm (n=1700) | caught 17%, false 79%, 0.16 mm (n=1630) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.90 (-0.3, n=1162) | 1.71 (-0.5, n=624) | 1.76 (-1.0, n=1317) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
