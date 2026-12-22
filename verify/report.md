# Forecast check

Updated 2026-12-22T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.33 (-0.3, n=1150) | 0.93 (+0.0, n=626) | 1.52 (-1.2, n=1366) | 1.07 (-0.9, n=1039) |
| 0-24 h | 1.17 (-0.1, n=718) | 0.91 (-0.1, n=379) | 1.49 (-1.3, n=785) | 1.00 (-0.8, n=674) |
| 25-48 h | 1.55 (-0.5, n=375) | 0.91 (+0.1, n=208) | 1.53 (-1.1, n=461) | 1.22 (-1.0, n=331) |
| 49-72 h | 1.96 (-0.4, n=57) | 1.28 (+0.7, n=39) | 1.76 (-1.2, n=120) | 1.07 (-0.3, n=34) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.38 (+1.4, n=320) | 1.24 (+1.2, n=175) | 0.77 (-0.6, n=380) | 0.68 (-0.5, n=290) |
| Sinj | 1.33 (-1.3, n=43) | 0.67 (-0.6, n=24) | 2.56 (-2.6, n=50) | 0.79 (-0.8, n=37) |
| Makarska | 2.20 (-2.2, n=320) | 1.02 (-0.6, n=175) | 3.38 (-3.4, n=380) | 1.93 (-1.9, n=290) |
| Hvar | 0.54 (-0.2, n=319) | 0.55 (-0.3, n=174) | 0.53 (-0.4, n=378) | 0.70 (-0.5, n=289) |
| Komiža | 1.07 (+0.7, n=148) | 0.96 (-0.5, n=78) | 0.99 (+0.7, n=178) | 0.95 (+0.0, n=133) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 26%, 0.61 mm (n=387) | caught 63%, false 29%, 0.61 mm (n=170) | caught 93%, false 48%, 0.79 mm (n=481) | caught 61%, false 42%, 0.62 mm (n=437) |
| 0-24 h | caught 37%, false 22%, 0.64 mm (n=284) | caught 62%, false 27%, 0.59 mm (n=130) | caught 94%, false 52%, 0.77 mm (n=325) | caught 60%, false 42%, 0.62 mm (n=308) |
| 25-48 h | caught 6%, false 57%, 0.56 mm (n=98) | caught 65%, false 35%, 0.68 mm (n=40) | caught 92%, false 39%, 0.89 mm (n=140) | caught 62%, false 40%, 0.70 mm (n=119) |
| 49-72 h | caught –, false 100%, 0.05 mm (n=5) | – | caught 100%, false 50%, 0.20 mm (n=16) | caught –, false 100%, 0.01 mm (n=10) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 36%, false 22%, 1.45 mm (n=1305) | caught 58%, false 19%, 1.36 mm (n=580) | caught 87%, false 31%, 1.27 mm (n=1575) | caught 56%, false 26%, 1.35 mm (n=1450) |
| 0-24 h | caught 40%, false 17%, 1.50 mm (n=880) | caught 54%, false 17%, 1.51 mm (n=410) | caught 85%, false 28%, 1.26 mm (n=975) | caught 55%, false 22%, 1.37 mm (n=940) |
| 25-48 h | caught 24%, false 39%, 1.38 mm (n=400) | caught 71%, false 25%, 1.01 mm (n=170) | caught 91%, false 34%, 1.41 mm (n=520) | caught 60%, false 34%, 1.42 mm (n=460) |
| 49-72 h | caught 0%, false 100%, 0.48 mm (n=25) | – | caught 75%, false 68%, 0.43 mm (n=80) | caught 11%, false 75%, 0.31 mm (n=50) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.14 (-0.2, n=320) | 2.07 (-0.3, n=175) | 2.52 (-1.8, n=380) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
