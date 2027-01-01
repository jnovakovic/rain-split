# Forecast check

Updated 2027-01-01T09:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.10 (-0.1, n=11771) | 1.17 (+0.2, n=5957) | 2.36 (-1.8, n=12460) | 1.57 (-1.1, n=12067) |
| 0-24 h | 2.02 (-0.2, n=4274) | 1.12 (+0.1, n=2157) | 2.24 (-1.7, n=4323) | 1.30 (-0.9, n=4230) |
| 25-48 h | 2.11 (-0.1, n=3931) | 1.15 (+0.2, n=1986) | 2.38 (-1.8, n=4017) | 1.41 (-1.0, n=3887) |
| 49-72 h | 2.19 (+0.0, n=3566) | 1.24 (+0.3, n=1814) | 2.48 (-1.9, n=4120) | 2.02 (-1.5, n=3950) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.22 (+2.2, n=3294) | 0.97 (+0.7, n=1668) | 1.59 (-1.5, n=3484) | 1.45 (-1.2, n=3381) |
| Sinj | 2.36 (-0.5, n=413) | 2.13 (+0.2, n=210) | 3.34 (-2.4, n=442) | 2.25 (-0.1, n=418) |
| Makarska | 3.09 (-3.1, n=3294) | 1.36 (-0.1, n=1668) | 4.44 (-4.4, n=3484) | 2.14 (-2.1, n=3381) |
| Hvar | 1.07 (-0.1, n=3269) | 1.01 (+0.0, n=1655) | 1.20 (-0.5, n=3457) | 1.25 (-0.8, n=3355) |
| Komiža | 1.85 (+1.4, n=1501) | 1.27 (-0.1, n=756) | 1.76 (+0.7, n=1593) | 1.08 (-0.0, n=1532) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6321) | caught 66%, false 54%, 0.11 mm (n=3130) | caught 92%, false 76%, 0.19 mm (n=6664) | caught 57%, false 62%, 0.10 mm (n=6619) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2276) | caught 65%, false 42%, 0.14 mm (n=1126) | caught 92%, false 71%, 0.23 mm (n=2302) | caught 60%, false 51%, 0.14 mm (n=2300) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2090) | caught 67%, false 58%, 0.13 mm (n=1036) | caught 94%, false 73%, 0.20 mm (n=2132) | caught 55%, false 59%, 0.10 mm (n=2111) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1955) | caught 67%, false 73%, 0.07 mm (n=968) | caught 86%, false 87%, 0.14 mm (n=2230) | caught 48%, false 84%, 0.07 mm (n=2208) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.22 mm (n=16140) | caught 41%, false 39%, 0.21 mm (n=7980) | caught 77%, false 55%, 0.24 mm (n=17045) | caught 46%, false 43%, 0.21 mm (n=16905) |
| 0-24 h | caught 38%, false 28%, 0.34 mm (n=5860) | caught 44%, false 29%, 0.31 mm (n=2900) | caught 79%, false 46%, 0.32 mm (n=5930) | caught 49%, false 33%, 0.32 mm (n=5920) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5380) | caught 41%, false 42%, 0.18 mm (n=2660) | caught 79%, false 54%, 0.27 mm (n=5500) | caught 46%, false 45%, 0.23 mm (n=5440) |
| 49-72 h | caught 33%, false 44%, 0.09 mm (n=4900) | caught 31%, false 56%, 0.10 mm (n=2420) | caught 68%, false 69%, 0.13 mm (n=5615) | caught 42%, false 57%, 0.09 mm (n=5545) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.95 (-0.6, n=3076) | 1.82 (-0.9, n=1668) | 1.86 (-1.3, n=3484) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
