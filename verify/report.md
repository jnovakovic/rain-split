# Forecast check

Updated 2026-12-25T22:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.3, n=5180) | 1.07 (+0.1, n=2651) | 2.25 (-1.8, n=5592) | 1.56 (-1.2, n=5184) |
| 0-24 h | 1.77 (-0.3, n=2070) | 0.98 (-0.1, n=1055) | 2.04 (-1.6, n=2143) | 1.29 (-1.0, n=2026) |
| 25-48 h | 2.01 (-0.5, n=1727) | 1.03 (+0.1, n=884) | 2.29 (-1.8, n=1813) | 1.47 (-1.1, n=1683) |
| 49-72 h | 2.13 (-0.2, n=1383) | 1.25 (+0.4, n=712) | 2.48 (-1.9, n=1636) | 2.05 (-1.5, n=1475) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.87 (+1.8, n=1440) | 1.03 (+0.9, n=738) | 1.27 (-1.2, n=1554) | 1.42 (-1.1, n=1443) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=202) | 1.80 (-0.9, n=183) |
| Makarska | 3.05 (-3.0, n=1440) | 1.11 (-0.3, n=738) | 4.59 (-4.6, n=1554) | 2.16 (-2.2, n=1443) |
| Hvar | 0.96 (-0.3, n=1439) | 0.90 (-0.2, n=737) | 1.01 (-0.7, n=1552) | 1.28 (-0.9, n=1442) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.73 (+0.9, n=730) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2601) | caught 61%, false 42%, 0.21 mm (n=1270) | caught 90%, false 64%, 0.23 mm (n=2804) | caught 52%, false 55%, 0.19 mm (n=2743) |
| 0-24 h | caught 36%, false 44%, 0.29 mm (n=1036) | caught 63%, false 33%, 0.25 mm (n=506) | caught 91%, false 62%, 0.33 mm (n=1076) | caught 59%, false 48%, 0.27 mm (n=1060) |
| 25-48 h | caught 10%, false 73%, 0.16 mm (n=850) | caught 61%, false 50%, 0.25 mm (n=416) | caught 93%, false 61%, 0.24 mm (n=892) | caught 51%, false 56%, 0.21 mm (n=871) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=715) | caught 33%, false 70%, 0.09 mm (n=348) | caught 72%, false 82%, 0.10 mm (n=836) | caught 12%, false 92%, 0.06 mm (n=812) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.43 mm (n=6840) | caught 45%, false 35%, 0.40 mm (n=3330) | caught 79%, false 52%, 0.42 mm (n=7395) | caught 46%, false 41%, 0.42 mm (n=7215) |
| 0-24 h | caught 39%, false 29%, 0.65 mm (n=2760) | caught 48%, false 26%, 0.58 mm (n=1350) | caught 82%, false 43%, 0.57 mm (n=2865) | caught 51%, false 31%, 0.60 mm (n=2820) |
| 25-48 h | caught 17%, false 57%, 0.41 mm (n=2280) | caught 46%, false 40%, 0.36 mm (n=1110) | caught 83%, false 53%, 0.47 mm (n=2400) | caught 46%, false 45%, 0.45 mm (n=2340) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1800) | caught 14%, false 82%, 0.17 mm (n=870) | caught 56%, false 79%, 0.17 mm (n=2130) | caught 17%, false 79%, 0.13 mm (n=2055) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.00 (-0.6, n=1371) | 1.81 (-0.7, n=738) | 1.84 (-1.1, n=1554) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
