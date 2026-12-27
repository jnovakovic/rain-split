# Forecast check

Updated 2026-12-27T01:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.00 (-0.3, n=6320) | 1.09 (+0.0, n=3221) | 2.42 (-2.0, n=6767) | 1.62 (-1.3, n=6375) |
| 0-24 h | 1.84 (-0.2, n=2450) | 1.00 (-0.1, n=1245) | 2.18 (-1.8, n=2514) | 1.32 (-1.0, n=2406) |
| 25-48 h | 2.07 (-0.4, n=2107) | 1.06 (-0.0, n=1074) | 2.46 (-2.0, n=2193) | 1.49 (-1.2, n=2063) |
| 49-72 h | 2.15 (-0.1, n=1763) | 1.25 (+0.2, n=902) | 2.67 (-2.2, n=2060) | 2.14 (-1.7, n=1906) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.00 (+2.0, n=1764) | 0.96 (+0.8, n=900) | 1.50 (-1.5, n=1887) | 1.59 (-1.3, n=1782) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.44 (-3.4, n=240) | 1.65 (-0.8, n=220) |
| Makarska | 3.09 (-3.1, n=1764) | 1.18 (-0.4, n=900) | 4.86 (-4.9, n=1887) | 2.19 (-2.2, n=1782) |
| Hvar | 1.00 (-0.2, n=1763) | 0.99 (-0.2, n=899) | 1.09 (-0.7, n=1885) | 1.29 (-0.9, n=1781) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.7, n=868) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3249) | caught 61%, false 42%, 0.17 mm (n=1594) | caught 90%, false 64%, 0.19 mm (n=3470) | caught 52%, false 55%, 0.15 mm (n=3421) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1252) | caught 63%, false 33%, 0.21 mm (n=614) | caught 91%, false 62%, 0.27 mm (n=1286) | caught 59%, false 48%, 0.22 mm (n=1276) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1066) | caught 61%, false 50%, 0.20 mm (n=524) | caught 93%, false 61%, 0.20 mm (n=1108) | caught 51%, false 56%, 0.17 mm (n=1087) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=931) | caught 33%, false 70%, 0.07 mm (n=456) | caught 72%, false 82%, 0.08 mm (n=1076) | caught 12%, false 92%, 0.05 mm (n=1058) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.35 mm (n=8460) | caught 45%, false 35%, 0.32 mm (n=4140) | caught 79%, false 52%, 0.35 mm (n=9060) | caught 46%, false 41%, 0.34 mm (n=8910) |
| 0-24 h | caught 39%, false 29%, 0.54 mm (n=3300) | caught 48%, false 26%, 0.49 mm (n=1620) | caught 82%, false 43%, 0.48 mm (n=3390) | caught 51%, false 31%, 0.50 mm (n=3360) |
| 25-48 h | caught 17%, false 57%, 0.33 mm (n=2820) | caught 46%, false 40%, 0.29 mm (n=1380) | caught 83%, false 53%, 0.38 mm (n=2940) | caught 46%, false 46%, 0.36 mm (n=2880) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2340) | caught 14%, false 82%, 0.13 mm (n=1140) | caught 56%, false 79%, 0.13 mm (n=2730) | caught 17%, false 79%, 0.10 mm (n=2670) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1668) | 1.94 (-0.9, n=900) | 2.10 (-1.5, n=1887) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
