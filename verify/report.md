# Forecast check

Updated 2026-12-31T11:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.17 (-0.1, n=10847) | 1.18 (+0.2, n=5495) | 2.40 (-1.8, n=11517) | 1.59 (-1.1, n=11105) |
| 0-24 h | 2.09 (-0.1, n=3966) | 1.13 (+0.1, n=2003) | 2.27 (-1.7, n=4035) | 1.32 (-0.9, n=3922) |
| 25-48 h | 2.19 (-0.1, n=3623) | 1.16 (+0.2, n=1832) | 2.42 (-1.8, n=3709) | 1.43 (-1.0, n=3579) |
| 49-72 h | 2.27 (+0.1, n=3258) | 1.27 (+0.3, n=1660) | 2.53 (-1.9, n=3773) | 2.05 (-1.5, n=3604) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.30 (+2.3, n=3030) | 0.97 (+0.7, n=1536) | 1.63 (-1.5, n=3215) | 1.50 (-1.2, n=3106) |
| Sinj | 2.42 (-0.4, n=377) | 2.28 (+0.2, n=192) | 3.37 (-2.4, n=405) | 2.35 (+0.1, n=381) |
| Makarska | 3.17 (-3.1, n=3030) | 1.36 (-0.0, n=1536) | 4.49 (-4.5, n=3215) | 2.12 (-2.0, n=3106) |
| Hvar | 1.12 (-0.1, n=3017) | 1.03 (+0.0, n=1529) | 1.22 (-0.5, n=3201) | 1.30 (-0.9, n=3092) |
| Komiža | 1.93 (+1.5, n=1393) | 1.30 (-0.0, n=702) | 1.84 (+0.8, n=1481) | 1.11 (-0.0, n=1420) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 56%, 0.08 mm (n=5793) | caught 61%, false 48%, 0.09 mm (n=2866) | caught 90%, false 71%, 0.12 mm (n=6126) | caught 52%, false 59%, 0.09 mm (n=6069) |
| 0-24 h | caught 36%, false 45%, 0.14 mm (n=2100) | caught 63%, false 36%, 0.12 mm (n=1038) | caught 91%, false 65%, 0.17 mm (n=2138) | caught 59%, false 48%, 0.13 mm (n=2124) |
| 25-48 h | caught 10%, false 78%, 0.07 mm (n=1914) | caught 61%, false 56%, 0.11 mm (n=948) | caught 93%, false 68%, 0.12 mm (n=1956) | caught 51%, false 57%, 0.09 mm (n=1935) |
| 49-72 h | caught 11%, false 87%, 0.02 mm (n=1779) | caught 33%, false 83%, 0.04 mm (n=880) | caught 72%, false 90%, 0.06 mm (n=2032) | caught 12%, false 95%, 0.03 mm (n=2010) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 42%, 0.20 mm (n=14820) | caught 42%, false 39%, 0.18 mm (n=7320) | caught 75%, false 58%, 0.21 mm (n=15700) | caught 45%, false 47%, 0.20 mm (n=15530) |
| 0-24 h | caught 37%, false 30%, 0.33 mm (n=5420) | caught 46%, false 27%, 0.30 mm (n=2680) | caught 80%, false 46%, 0.30 mm (n=5520) | caught 50%, false 34%, 0.31 mm (n=5480) |
| 25-48 h | caught 17%, false 59%, 0.19 mm (n=4940) | caught 43%, false 44%, 0.17 mm (n=2440) | caught 78%, false 58%, 0.23 mm (n=5060) | caught 44%, false 49%, 0.21 mm (n=5000) |
| 49-72 h | caught 7%, false 84%, 0.05 mm (n=4460) | caught 13%, false 84%, 0.07 mm (n=2200) | caught 49%, false 84%, 0.08 mm (n=5120) | caught 21%, false 82%, 0.06 mm (n=5050) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.96 (-0.6, n=2834) | 1.77 (-0.9, n=1536) | 1.80 (-1.2, n=3215) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
