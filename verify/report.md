# Forecast check

Updated 2026-12-30T19:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.20 (-0.1, n=10175) | 1.20 (+0.2, n=5159) | 2.42 (-1.8, n=10807) | 1.62 (-1.2, n=10410) |
| 0-24 h | 2.11 (-0.1, n=3742) | 1.14 (+0.1, n=1891) | 2.27 (-1.7, n=3806) | 1.33 (-0.9, n=3698) |
| 25-48 h | 2.22 (-0.1, n=3399) | 1.18 (+0.2, n=1720) | 2.43 (-1.8, n=3485) | 1.47 (-1.0, n=3355) |
| 49-72 h | 2.31 (+0.1, n=3034) | 1.30 (+0.4, n=1548) | 2.57 (-1.9, n=3516) | 2.09 (-1.6, n=3357) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.34 (+2.3, n=2838) | 0.96 (+0.6, n=1440) | 1.65 (-1.6, n=3012) | 1.56 (-1.3, n=2907) |
| Sinj | 2.48 (-0.4, n=353) | 2.41 (+0.2, n=180) | 3.42 (-2.4, n=379) | 2.44 (+0.1, n=356) |
| Makarska | 3.16 (-3.1, n=2838) | 1.37 (+0.1, n=1440) | 4.46 (-4.5, n=3012) | 2.09 (-2.0, n=2907) |
| Hvar | 1.17 (-0.1, n=2837) | 1.06 (+0.1, n=1439) | 1.26 (-0.5, n=3010) | 1.33 (-0.9, n=2906) |
| Komiža | 1.98 (+1.5, n=1309) | 1.33 (-0.0, n=660) | 1.90 (+0.8, n=1394) | 1.13 (-0.1, n=1334) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5409) | caught 61%, false 42%, 0.10 mm (n=2674) | caught 90%, false 64%, 0.11 mm (n=5720) | caught 52%, false 55%, 0.09 mm (n=5671) |
| 0-24 h | caught 36%, false 44%, 0.15 mm (n=1972) | caught 63%, false 33%, 0.13 mm (n=974) | caught 91%, false 62%, 0.18 mm (n=2006) | caught 59%, false 48%, 0.14 mm (n=1996) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1786) | caught 61%, false 51%, 0.12 mm (n=884) | caught 93%, false 61%, 0.12 mm (n=1828) | caught 51%, false 56%, 0.10 mm (n=1807) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1651) | caught 33%, false 70%, 0.04 mm (n=816) | caught 72%, false 82%, 0.05 mm (n=1886) | caught 12%, false 92%, 0.03 mm (n=1868) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.21 mm (n=13860) | caught 44%, false 36%, 0.20 mm (n=6840) | caught 78%, false 52%, 0.21 mm (n=14685) | caught 45%, false 41%, 0.21 mm (n=14535) |
| 0-24 h | caught 38%, false 29%, 0.35 mm (n=5100) | caught 48%, false 26%, 0.31 mm (n=2520) | caught 81%, false 43%, 0.32 mm (n=5190) | caught 50%, false 31%, 0.33 mm (n=5160) |
| 25-48 h | caught 17%, false 57%, 0.20 mm (n=4620) | caught 45%, false 40%, 0.18 mm (n=2280) | caught 81%, false 53%, 0.24 mm (n=4740) | caught 45%, false 46%, 0.22 mm (n=4680) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=4140) | caught 12%, false 82%, 0.07 mm (n=2040) | caught 52%, false 79%, 0.08 mm (n=4755) | caught 16%, false 79%, 0.06 mm (n=4695) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.91 (-0.8, n=2658) | 1.76 (-0.9, n=1440) | 1.75 (-1.2, n=3012) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
