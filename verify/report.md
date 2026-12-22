# Forecast check

Updated 2026-12-22T03:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.39 (-0.3, n=1246) | 0.95 (+0.1, n=677) | 1.53 (-1.2, n=1483) | 1.08 (-0.8, n=1129) |
| 0-24 h | 1.21 (-0.1, n=754) | 0.91 (-0.0, n=397) | 1.47 (-1.2, n=833) | 1.01 (-0.8, n=710) |
| 25-48 h | 1.59 (-0.5, n=411) | 0.91 (+0.2, n=226) | 1.54 (-1.2, n=497) | 1.21 (-0.9, n=367) |
| 49-72 h | 2.04 (-0.2, n=81) | 1.40 (+1.0, n=54) | 1.76 (-1.3, n=153) | 1.12 (-0.1, n=52) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=352) | 1.28 (+1.3, n=192) | 0.80 (-0.7, n=418) | 0.71 (-0.4, n=320) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.54 (-2.5, n=51) | 0.79 (-0.8, n=37) |
| Makarska | 2.27 (-2.3, n=352) | 1.03 (-0.4, n=192) | 3.32 (-3.3, n=418) | 1.88 (-1.9, n=320) |
| Hvar | 0.57 (-0.3, n=351) | 0.55 (-0.2, n=191) | 0.55 (-0.4, n=416) | 0.73 (-0.6, n=319) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 1.00 (+0.8, n=180) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 28%, 0.58 mm (n=416) | caught 63%, false 28%, 0.60 mm (n=184) | caught 94%, false 48%, 0.76 mm (n=516) | caught 59%, false 43%, 0.59 mm (n=467) |
| 0-24 h | caught 37%, false 22%, 0.63 mm (n=296) | caught 62%, false 26%, 0.60 mm (n=136) | caught 94%, false 52%, 0.75 mm (n=340) | caught 60%, false 42%, 0.60 mm (n=320) |
| 25-48 h | caught 5%, false 62%, 0.50 mm (n=110) | caught 64%, false 33%, 0.59 mm (n=46) | caught 93%, false 40%, 0.84 mm (n=152) | caught 60%, false 42%, 0.65 mm (n=131) |
| 49-72 h | caught 0%, false 100%, 0.05 mm (n=10) | caught 100%, false 0%, 0.27 mm (n=2) | caught 100%, false 50%, 0.28 mm (n=24) | caught 0%, false 100%, 0.02 mm (n=16) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 25%, 1.44 mm (n=1450) | caught 53%, false 20%, 1.37 mm (n=650) | caught 87%, false 33%, 1.26 mm (n=1750) | caught 53%, false 28%, 1.35 mm (n=1600) |
| 0-24 h | caught 40%, false 19%, 1.50 mm (n=940) | caught 52%, false 17%, 1.50 mm (n=440) | caught 85%, false 30%, 1.24 mm (n=1050) | caught 54%, false 23%, 1.37 mm (n=1000) |
| 25-48 h | caught 21%, false 42%, 1.38 mm (n=460) | caught 61%, false 26%, 1.06 mm (n=200) | caught 90%, false 35%, 1.40 mm (n=580) | caught 56%, false 37%, 1.41 mm (n=520) |
| 49-72 h | caught 0%, false 100%, 1.02 mm (n=50) | caught 20%, false 50%, 1.79 mm (n=10) | caught 80%, false 57%, 0.79 mm (n=120) | caught 4%, false 83%, 0.68 mm (n=80) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.0, n=352) | 2.10 (-0.1, n=192) | 2.42 (-1.6, n=418) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
