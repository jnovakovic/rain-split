# Forecast check

Updated 2026-12-30T07:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.22 (-0.1, n=9635) | 1.22 (+0.2, n=4889) | 2.47 (-1.8, n=10245) | 1.64 (-1.2, n=9848) |
| 0-24 h | 2.12 (-0.1, n=3562) | 1.15 (+0.1, n=1801) | 2.30 (-1.7, n=3627) | 1.34 (-1.0, n=3518) |
| 25-48 h | 2.23 (-0.1, n=3219) | 1.20 (+0.2, n=1630) | 2.49 (-1.9, n=3305) | 1.48 (-1.0, n=3175) |
| 49-72 h | 2.32 (+0.1, n=2854) | 1.32 (+0.4, n=1458) | 2.64 (-2.0, n=3313) | 2.13 (-1.6, n=3155) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.34 (+2.3, n=2694) | 0.93 (+0.6, n=1368) | 1.70 (-1.6, n=2862) | 1.60 (-1.4, n=2757) |
| Sinj | 2.53 (-0.4, n=341) | 2.46 (+0.2, n=174) | 3.48 (-2.5, n=366) | 2.45 (+0.1, n=344) |
| Makarska | 3.17 (-3.1, n=2694) | 1.39 (+0.1, n=1368) | 4.54 (-4.5, n=2862) | 2.09 (-2.0, n=2757) |
| Hvar | 1.17 (-0.0, n=2693) | 1.10 (+0.1, n=1367) | 1.28 (-0.5, n=2860) | 1.33 (-0.9, n=2756) |
| Komiža | 2.07 (+1.6, n=1213) | 1.37 (+0.0, n=612) | 1.98 (+0.8, n=1295) | 1.16 (-0.1, n=1234) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5121) | caught 61%, false 42%, 0.10 mm (n=2530) | caught 90%, false 64%, 0.12 mm (n=5420) | caught 52%, false 55%, 0.10 mm (n=5371) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1876) | caught 63%, false 33%, 0.14 mm (n=926) | caught 91%, false 62%, 0.18 mm (n=1910) | caught 59%, false 48%, 0.15 mm (n=1900) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1690) | caught 61%, false 50%, 0.12 mm (n=836) | caught 93%, false 61%, 0.13 mm (n=1732) | caught 51%, false 56%, 0.10 mm (n=1711) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1555) | caught 33%, false 70%, 0.04 mm (n=768) | caught 72%, false 82%, 0.05 mm (n=1778) | caught 12%, false 92%, 0.03 mm (n=1760) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.22 mm (n=13140) | caught 44%, false 35%, 0.21 mm (n=6480) | caught 78%, false 52%, 0.22 mm (n=13935) | caught 45%, false 41%, 0.22 mm (n=13785) |
| 0-24 h | caught 38%, false 29%, 0.37 mm (n=4860) | caught 48%, false 26%, 0.33 mm (n=2400) | caught 81%, false 43%, 0.33 mm (n=4950) | caught 50%, false 31%, 0.34 mm (n=4920) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4380) | caught 45%, false 40%, 0.19 mm (n=2160) | caught 81%, false 53%, 0.25 mm (n=4500) | caught 45%, false 46%, 0.24 mm (n=4440) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3900) | caught 12%, false 82%, 0.08 mm (n=1920) | caught 52%, false 79%, 0.08 mm (n=4485) | caught 16%, false 79%, 0.06 mm (n=4425) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.9, n=2526) | 1.78 (-1.0, n=1368) | 1.77 (-1.2, n=2862) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
