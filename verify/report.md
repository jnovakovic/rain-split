# Forecast check

Updated 2026-12-26T13:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.97 (-0.4, n=5816) | 1.09 (-0.0, n=2969) | 2.35 (-1.9, n=6237) | 1.64 (-1.3, n=5852) |
| 0-24 h | 1.80 (-0.3, n=2282) | 1.00 (-0.1, n=1161) | 2.13 (-1.7, n=2343) | 1.34 (-1.1, n=2238) |
| 25-48 h | 2.04 (-0.5, n=1939) | 1.05 (-0.1, n=990) | 2.38 (-2.0, n=2025) | 1.53 (-1.2, n=1895) |
| 49-72 h | 2.12 (-0.2, n=1595) | 1.26 (+0.2, n=818) | 2.59 (-2.1, n=1869) | 2.16 (-1.7, n=1719) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.85 (+1.8, n=1620) | 0.98 (+0.8, n=828) | 1.40 (-1.4, n=1737) | 1.59 (-1.3, n=1632) |
| Sinj | 1.96 (-1.3, n=198) | 1.53 (-0.6, n=102) | 3.18 (-3.2, n=215) | 1.72 (-0.9, n=196) |
| Makarska | 3.15 (-3.1, n=1620) | 1.16 (-0.4, n=828) | 4.77 (-4.8, n=1737) | 2.26 (-2.2, n=1632) |
| Hvar | 1.00 (-0.3, n=1619) | 0.96 (-0.3, n=827) | 1.08 (-0.8, n=1735) | 1.32 (-0.9, n=1631) |
| Komiža | 1.77 (+1.2, n=759) | 1.32 (-0.1, n=384) | 1.69 (+0.8, n=813) | 1.10 (-0.1, n=761) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.16 mm (n=2961) | caught 61%, false 42%, 0.18 mm (n=1450) | caught 90%, false 64%, 0.21 mm (n=3170) | caught 52%, false 55%, 0.16 mm (n=3121) |
| 0-24 h | caught 36%, false 44%, 0.26 mm (n=1156) | caught 63%, false 33%, 0.23 mm (n=566) | caught 91%, false 62%, 0.30 mm (n=1190) | caught 59%, false 48%, 0.24 mm (n=1180) |
| 25-48 h | caught 10%, false 73%, 0.14 mm (n=970) | caught 61%, false 50%, 0.22 mm (n=476) | caught 93%, false 61%, 0.21 mm (n=1012) | caught 51%, false 56%, 0.18 mm (n=991) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=835) | caught 33%, false 70%, 0.08 mm (n=408) | caught 72%, false 82%, 0.09 mm (n=968) | caught 12%, false 92%, 0.06 mm (n=950) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.38 mm (n=7740) | caught 45%, false 35%, 0.35 mm (n=3780) | caught 79%, false 52%, 0.38 mm (n=8310) | caught 46%, false 41%, 0.37 mm (n=8160) |
| 0-24 h | caught 39%, false 29%, 0.58 mm (n=3060) | caught 48%, false 26%, 0.53 mm (n=1500) | caught 82%, false 43%, 0.52 mm (n=3150) | caught 51%, false 31%, 0.54 mm (n=3120) |
| 25-48 h | caught 17%, false 57%, 0.37 mm (n=2580) | caught 46%, false 40%, 0.32 mm (n=1260) | caught 83%, false 53%, 0.42 mm (n=2700) | caught 46%, false 46%, 0.40 mm (n=2640) |
| 49-72 h | caught 6%, false 80%, 0.10 mm (n=2100) | caught 14%, false 82%, 0.14 mm (n=1020) | caught 56%, false 79%, 0.15 mm (n=2460) | caught 17%, false 79%, 0.11 mm (n=2400) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.11 (-0.8, n=1536) | 1.89 (-0.8, n=828) | 2.05 (-1.4, n=1737) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
