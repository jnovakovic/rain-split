# Forecast check

Updated 2026-12-22T09:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.51 (-0.1, n=1496) | 1.04 (+0.3, n=809) | 1.51 (-1.1, n=1725) | 1.12 (-0.5, n=1368) |
| 0-24 h | 1.27 (-0.1, n=842) | 0.93 (+0.1, n=441) | 1.46 (-1.2, n=891) | 1.01 (-0.7, n=798) |
| 25-48 h | 1.67 (-0.3, n=499) | 0.99 (+0.3, n=270) | 1.52 (-1.1, n=585) | 1.22 (-0.6, n=455) |
| 49-72 h | 2.27 (+0.5, n=155) | 1.65 (+1.4, n=98) | 1.68 (-1.0, n=249) | 1.53 (+0.8, n=115) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.64 (+1.6, n=420) | 1.35 (+1.3, n=228) | 0.76 (-0.6, n=484) | 0.86 (-0.1, n=385) |
| Sinj | 1.21 (-1.2, n=54) | 0.70 (-0.7, n=30) | 2.56 (-2.6, n=62) | 0.69 (-0.6, n=48) |
| Makarska | 2.28 (-2.3, n=420) | 1.09 (-0.1, n=228) | 3.24 (-3.2, n=484) | 1.71 (-1.7, n=385) |
| Hvar | 0.71 (-0.0, n=419) | 0.70 (+0.1, n=227) | 0.57 (-0.3, n=482) | 0.88 (-0.2, n=384) |
| Komiža | 1.33 (+1.0, n=183) | 1.06 (-0.1, n=96) | 1.14 (+0.9, n=213) | 1.06 (+0.3, n=166) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 33%, 0.78 mm (n=478) | caught 63%, false 29%, 0.86 mm (n=214) | caught 92%, false 47%, 0.82 mm (n=576) | caught 56%, false 44%, 0.77 mm (n=532) |
| 0-24 h | caught 37%, false 27%, 0.76 mm (n=320) | caught 64%, false 25%, 0.65 mm (n=148) | caught 92%, false 51%, 0.79 mm (n=356) | caught 61%, false 42%, 0.68 mm (n=344) |
| 25-48 h | caught 7%, false 64%, 0.83 mm (n=134) | caught 63%, false 34%, 1.29 mm (n=58) | caught 94%, false 38%, 0.90 mm (n=176) | caught 52%, false 46%, 0.93 mm (n=155) |
| 49-72 h | caught 0%, false 100%, 0.76 mm (n=24) | caught 40%, false 50%, 1.86 mm (n=8) | caught 83%, false 44%, 0.70 mm (n=44) | caught 15%, false 67%, 0.87 mm (n=33) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 33%, 1.56 mm (n=1760) | caught 52%, false 28%, 1.54 mm (n=800) | caught 87%, false 37%, 1.33 mm (n=2050) | caught 52%, false 34%, 1.45 mm (n=1925) |
| 0-24 h | caught 41%, false 26%, 1.60 mm (n=1060) | caught 52%, false 23%, 1.53 mm (n=500) | caught 85%, false 32%, 1.30 mm (n=1130) | caught 54%, false 28%, 1.44 mm (n=1120) |
| 25-48 h | caught 20%, false 52%, 1.53 mm (n=580) | caught 56%, false 34%, 1.46 mm (n=260) | caught 91%, false 39%, 1.45 mm (n=700) | caught 53%, false 41%, 1.54 mm (n=640) |
| 49-72 h | caught 13%, false 60%, 1.32 mm (n=120) | caught 32%, false 54%, 2.22 mm (n=40) | caught 86%, false 56%, 1.12 mm (n=220) | caught 28%, false 48%, 1.14 mm (n=165) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 10.0 (-8.6, n=10) | 5.6 (-3.9, n=10) | 7.7 (+0.8, n=10) | 8.8 (-6.8, n=10) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.21 (+0.0, n=420) | 2.06 (-0.1, n=228) | 2.39 (-1.6, n=484) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
