# Forecast check

Updated 2027-01-01T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.11 (-0.1, n=11399) | 1.17 (+0.2, n=5771) | 2.38 (-1.8, n=12090) | 1.58 (-1.2, n=11681) |
| 0-24 h | 2.03 (-0.1, n=4150) | 1.12 (+0.1, n=2095) | 2.25 (-1.7, n=4218) | 1.30 (-0.9, n=4106) |
| 25-48 h | 2.13 (-0.1, n=3807) | 1.16 (+0.2, n=1924) | 2.39 (-1.8, n=3893) | 1.42 (-1.0, n=3763) |
| 49-72 h | 2.20 (+0.0, n=3442) | 1.26 (+0.3, n=1752) | 2.50 (-1.9, n=3979) | 2.03 (-1.5, n=3812) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.25 (+2.2, n=3186) | 0.97 (+0.7, n=1614) | 1.61 (-1.5, n=3376) | 1.47 (-1.2, n=3269) |
| Sinj | 2.38 (-0.5, n=401) | 2.18 (+0.2, n=204) | 3.37 (-2.5, n=430) | 2.29 (-0.0, n=405) |
| Makarska | 3.09 (-3.1, n=3186) | 1.36 (-0.1, n=1614) | 4.47 (-4.5, n=3376) | 2.13 (-2.0, n=3269) |
| Hvar | 1.08 (-0.1, n=3161) | 1.01 (+0.0, n=1601) | 1.20 (-0.5, n=3350) | 1.26 (-0.8, n=3243) |
| Komiža | 1.85 (+1.4, n=1465) | 1.29 (-0.1, n=738) | 1.76 (+0.7, n=1558) | 1.08 (-0.0, n=1495) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 27%, false 65%, 0.08 mm (n=6105) | caught 61%, false 55%, 0.09 mm (n=3022) | caught 90%, false 77%, 0.15 mm (n=6448) | caught 51%, false 64%, 0.09 mm (n=6395) |
| 0-24 h | caught 37%, false 51%, 0.14 mm (n=2204) | caught 63%, false 40%, 0.12 mm (n=1090) | caught 91%, false 71%, 0.19 mm (n=2240) | caught 57%, false 50%, 0.13 mm (n=2228) |
| 25-48 h | caught 11%, false 82%, 0.07 mm (n=2018) | caught 63%, false 61%, 0.11 mm (n=1000) | caught 93%, false 75%, 0.16 mm (n=2060) | caught 49%, false 61%, 0.09 mm (n=2039) |
| 49-72 h | caught 17%, false 89%, 0.02 mm (n=1883) | caught 36%, false 87%, 0.04 mm (n=932) | caught 76%, false 92%, 0.10 mm (n=2148) | caught 14%, false 96%, 0.04 mm (n=2128) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 31%, false 40%, 0.20 mm (n=15600) | caught 38%, false 42%, 0.18 mm (n=7710) | caught 76%, false 58%, 0.22 mm (n=16505) | caught 43%, false 47%, 0.20 mm (n=16345) |
| 0-24 h | caught 38%, false 30%, 0.32 mm (n=5680) | caught 43%, false 30%, 0.29 mm (n=2810) | caught 79%, false 48%, 0.31 mm (n=5775) | caught 48%, false 35%, 0.30 mm (n=5740) |
| 25-48 h | caught 22%, false 53%, 0.19 mm (n=5200) | caught 37%, false 47%, 0.17 mm (n=2570) | caught 78%, false 57%, 0.24 mm (n=5320) | caught 42%, false 49%, 0.21 mm (n=5260) |
| 49-72 h | caught 23%, false 56%, 0.05 mm (n=4720) | caught 18%, false 74%, 0.07 mm (n=2330) | caught 61%, false 77%, 0.11 mm (n=5410) | caught 31%, false 70%, 0.07 mm (n=5345) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=2977) | 1.82 (-0.9, n=1614) | 1.86 (-1.3, n=3376) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
