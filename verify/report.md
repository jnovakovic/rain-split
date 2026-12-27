# Forecast check

Updated 2026-12-27T18:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.2, n=7052) | 1.14 (+0.1, n=3587) | 2.47 (-2.0, n=7535) | 1.60 (-1.2, n=7136) |
| 0-24 h | 1.96 (-0.2, n=2694) | 1.06 (-0.0, n=1367) | 2.24 (-1.8, n=2762) | 1.32 (-1.0, n=2650) |
| 25-48 h | 2.12 (-0.3, n=2351) | 1.12 (+0.0, n=1196) | 2.50 (-2.0, n=2437) | 1.47 (-1.1, n=2307) |
| 49-72 h | 2.22 (-0.0, n=2007) | 1.29 (+0.3, n=1024) | 2.70 (-2.2, n=2336) | 2.09 (-1.6, n=2179) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.16 (+2.1, n=1968) | 0.97 (+0.8, n=1002) | 1.58 (-1.5, n=2101) | 1.52 (-1.2, n=1994) |
| Sinj | 2.14 (-1.1, n=246) | 1.82 (-0.5, n=126) | 3.37 (-3.3, n=265) | 1.92 (-0.6, n=245) |
| Makarska | 3.12 (-3.1, n=1968) | 1.25 (-0.3, n=1002) | 4.89 (-4.9, n=2101) | 2.18 (-2.2, n=1994) |
| Hvar | 1.06 (-0.1, n=1967) | 1.03 (-0.1, n=1001) | 1.12 (-0.6, n=2099) | 1.28 (-0.8, n=1993) |
| Komiža | 1.90 (+1.4, n=903) | 1.34 (-0.1, n=456) | 1.79 (+0.7, n=969) | 1.14 (-0.0, n=910) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.13 mm (n=3657) | caught 61%, false 42%, 0.15 mm (n=1798) | caught 90%, false 64%, 0.17 mm (n=3898) | caught 52%, false 55%, 0.13 mm (n=3845) |
| 0-24 h | caught 36%, false 44%, 0.21 mm (n=1388) | caught 63%, false 33%, 0.19 mm (n=682) | caught 91%, false 62%, 0.25 mm (n=1424) | caught 59%, false 48%, 0.20 mm (n=1412) |
| 25-48 h | caught 10%, false 73%, 0.12 mm (n=1202) | caught 61%, false 50%, 0.17 mm (n=592) | caught 93%, false 61%, 0.17 mm (n=1244) | caught 51%, false 56%, 0.15 mm (n=1223) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1067) | caught 33%, false 70%, 0.06 mm (n=524) | caught 72%, false 82%, 0.07 mm (n=1230) | caught 12%, false 92%, 0.04 mm (n=1210) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.31 mm (n=9480) | caught 45%, false 35%, 0.29 mm (n=4650) | caught 79%, false 52%, 0.31 mm (n=10130) | caught 46%, false 41%, 0.30 mm (n=9970) |
| 0-24 h | caught 39%, false 29%, 0.49 mm (n=3640) | caught 48%, false 26%, 0.44 mm (n=1790) | caught 82%, false 43%, 0.44 mm (n=3735) | caught 51%, false 31%, 0.46 mm (n=3700) |
| 25-48 h | caught 17%, false 57%, 0.30 mm (n=3160) | caught 46%, false 40%, 0.26 mm (n=1550) | caught 83%, false 53%, 0.34 mm (n=3280) | caught 46%, false 46%, 0.33 mm (n=3220) |
| 49-72 h | caught 6%, false 80%, 0.08 mm (n=2680) | caught 14%, false 82%, 0.11 mm (n=1310) | caught 56%, false 79%, 0.12 mm (n=3115) | caught 17%, false 79%, 0.09 mm (n=3050) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.02 (-0.9, n=1855) | 1.87 (-1.0, n=1002) | 1.95 (-1.4, n=2101) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
