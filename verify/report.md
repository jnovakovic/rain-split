# Forecast check

Updated 2026-12-25T17:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.93 (-0.3, n=4952) | 1.08 (+0.1, n=2537) | 2.22 (-1.8, n=5350) | 1.54 (-1.2, n=4949) |
| 0-24 h | 1.75 (-0.3, n=1994) | 0.98 (-0.0, n=1017) | 2.01 (-1.6, n=2065) | 1.26 (-1.0, n=1950) |
| 25-48 h | 2.00 (-0.5, n=1651) | 1.04 (+0.1, n=846) | 2.26 (-1.8, n=1737) | 1.45 (-1.1, n=1607) |
| 49-72 h | 2.12 (-0.2, n=1307) | 1.28 (+0.4, n=674) | 2.44 (-1.9, n=1548) | 2.02 (-1.5, n=1392) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1380) | 1.04 (+1.0, n=708) | 1.20 (-1.1, n=1490) | 1.35 (-1.0, n=1381) |
| Sinj | 2.07 (-1.3, n=174) | 1.53 (-0.5, n=90) | 3.16 (-3.1, n=189) | 1.89 (-0.9, n=171) |
| Makarska | 3.02 (-3.0, n=1380) | 1.13 (-0.3, n=708) | 4.55 (-4.5, n=1490) | 2.14 (-2.1, n=1381) |
| Hvar | 0.97 (-0.3, n=1379) | 0.90 (-0.2, n=707) | 1.02 (-0.7, n=1488) | 1.26 (-0.8, n=1380) |
| Komiža | 1.75 (+1.1, n=639) | 1.32 (-0.0, n=324) | 1.69 (+0.8, n=693) | 1.11 (-0.2, n=636) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.19 mm (n=2481) | caught 61%, false 42%, 0.22 mm (n=1210) | caught 90%, false 64%, 0.24 mm (n=2676) | caught 52%, false 55%, 0.20 mm (n=2619) |
| 0-24 h | caught 36%, false 44%, 0.30 mm (n=996) | caught 63%, false 33%, 0.26 mm (n=486) | caught 91%, false 62%, 0.34 mm (n=1034) | caught 59%, false 48%, 0.28 mm (n=1020) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=810) | caught 61%, false 50%, 0.26 mm (n=396) | caught 93%, false 61%, 0.26 mm (n=852) | caught 51%, false 56%, 0.22 mm (n=831) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=675) | caught 33%, false 70%, 0.10 mm (n=328) | caught 72%, false 82%, 0.11 mm (n=790) | caught 12%, false 92%, 0.07 mm (n=768) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.45 mm (n=6540) | caught 45%, false 35%, 0.42 mm (n=3180) | caught 79%, false 52%, 0.44 mm (n=7075) | caught 46%, false 40%, 0.43 mm (n=6905) |
| 0-24 h | caught 39%, false 29%, 0.67 mm (n=2660) | caught 48%, false 26%, 0.61 mm (n=1300) | caught 82%, false 43%, 0.59 mm (n=2760) | caught 51%, false 30%, 0.62 mm (n=2720) |
| 25-48 h | caught 17%, false 57%, 0.43 mm (n=2180) | caught 46%, false 40%, 0.38 mm (n=1060) | caught 83%, false 53%, 0.49 mm (n=2300) | caught 46%, false 45%, 0.47 mm (n=2240) |
| 49-72 h | caught 6%, false 80%, 0.12 mm (n=1700) | caught 14%, false 82%, 0.18 mm (n=820) | caught 56%, false 79%, 0.18 mm (n=2015) | caught 17%, false 79%, 0.13 mm (n=1945) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.94 (-0.5, n=1316) | 1.75 (-0.6, n=708) | 1.77 (-1.0, n=1490) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
