# Forecast check

Updated 2026-12-27T00:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.00 (-0.3, n=6284) | 1.09 (-0.0, n=3203) | 2.41 (-2.0, n=6734) | 1.62 (-1.3, n=6336) |
| 0-24 h | 1.84 (-0.2, n=2438) | 1.00 (-0.1, n=1239) | 2.18 (-1.8, n=2505) | 1.32 (-1.0, n=2394) |
| 25-48 h | 2.07 (-0.4, n=2095) | 1.06 (-0.0, n=1068) | 2.45 (-2.0, n=2181) | 1.49 (-1.2, n=2051) |
| 49-72 h | 2.14 (-0.1, n=1751) | 1.25 (+0.2, n=896) | 2.66 (-2.2, n=2048) | 2.14 (-1.7, n=1891) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.99 (+2.0, n=1752) | 0.96 (+0.8, n=894) | 1.49 (-1.4, n=1876) | 1.58 (-1.3, n=1769) |
| Sinj | 1.92 (-1.3, n=222) | 1.51 (-0.7, n=114) | 3.44 (-3.4, n=240) | 1.65 (-0.8, n=220) |
| Makarska | 3.10 (-3.1, n=1752) | 1.17 (-0.4, n=894) | 4.86 (-4.9, n=1876) | 2.20 (-2.2, n=1769) |
| Hvar | 1.00 (-0.2, n=1751) | 0.98 (-0.2, n=893) | 1.09 (-0.7, n=1874) | 1.29 (-0.9, n=1768) |
| Komiža | 1.84 (+1.3, n=807) | 1.32 (-0.1, n=408) | 1.71 (+0.7, n=868) | 1.15 (-0.0, n=810) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.14 mm (n=3225) | caught 61%, false 42%, 0.17 mm (n=1582) | caught 90%, false 64%, 0.19 mm (n=3448) | caught 52%, false 55%, 0.15 mm (n=3395) |
| 0-24 h | caught 36%, false 44%, 0.24 mm (n=1244) | caught 63%, false 33%, 0.21 mm (n=610) | caught 91%, false 62%, 0.27 mm (n=1280) | caught 59%, false 48%, 0.22 mm (n=1268) |
| 25-48 h | caught 10%, false 73%, 0.13 mm (n=1058) | caught 61%, false 50%, 0.20 mm (n=520) | caught 93%, false 61%, 0.20 mm (n=1100) | caught 51%, false 56%, 0.17 mm (n=1079) |
| 49-72 h | caught 11%, false 60%, 0.03 mm (n=923) | caught 33%, false 70%, 0.07 mm (n=452) | caught 72%, false 82%, 0.08 mm (n=1068) | caught 12%, false 92%, 0.05 mm (n=1048) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.35 mm (n=8400) | caught 45%, false 35%, 0.32 mm (n=4110) | caught 79%, false 52%, 0.35 mm (n=9005) | caught 46%, false 41%, 0.34 mm (n=8845) |
| 0-24 h | caught 39%, false 29%, 0.55 mm (n=3280) | caught 48%, false 26%, 0.49 mm (n=1610) | caught 82%, false 43%, 0.48 mm (n=3375) | caught 51%, false 31%, 0.51 mm (n=3340) |
| 25-48 h | caught 17%, false 57%, 0.34 mm (n=2800) | caught 46%, false 40%, 0.29 mm (n=1370) | caught 83%, false 53%, 0.39 mm (n=2920) | caught 46%, false 46%, 0.37 mm (n=2860) |
| 49-72 h | caught 6%, false 80%, 0.09 mm (n=2320) | caught 14%, false 82%, 0.13 mm (n=1130) | caught 56%, false 79%, 0.14 mm (n=2710) | caught 17%, false 79%, 0.10 mm (n=2645) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.13 (-0.9, n=1657) | 1.94 (-0.9, n=894) | 2.11 (-1.5, n=1876) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
