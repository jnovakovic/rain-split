# Forecast check

Updated 2026-12-30T05:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.20 (-0.0, n=9539) | 1.21 (+0.2, n=4841) | 2.47 (-1.8, n=10157) | 1.62 (-1.2, n=9744) |
| 0-24 h | 2.10 (-0.1, n=3530) | 1.13 (+0.1, n=1785) | 2.30 (-1.7, n=3603) | 1.33 (-1.0, n=3486) |
| 25-48 h | 2.21 (-0.1, n=3187) | 1.19 (+0.2, n=1614) | 2.49 (-1.9, n=3273) | 1.46 (-1.0, n=3143) |
| 49-72 h | 2.30 (+0.1, n=2822) | 1.32 (+0.3, n=1442) | 2.64 (-2.0, n=3281) | 2.11 (-1.6, n=3115) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.33 (+2.3, n=2670) | 0.93 (+0.6, n=1356) | 1.70 (-1.6, n=2840) | 1.61 (-1.4, n=2731) |
| Sinj | 2.37 (-0.7, n=329) | 2.28 (-0.0, n=168) | 3.41 (-2.8, n=355) | 2.25 (-0.2, n=331) |
| Makarska | 3.13 (-3.1, n=2670) | 1.38 (+0.1, n=1356) | 4.54 (-4.5, n=2840) | 2.09 (-2.0, n=2731) |
| Hvar | 1.15 (-0.0, n=2669) | 1.10 (+0.1, n=1355) | 1.27 (-0.4, n=2838) | 1.30 (-0.8, n=2730) |
| Komiža | 2.09 (+1.6, n=1201) | 1.38 (+0.0, n=606) | 1.99 (+0.8, n=1284) | 1.16 (-0.0, n=1221) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.09 mm (n=5073) | caught 61%, false 42%, 0.11 mm (n=2506) | caught 90%, false 64%, 0.12 mm (n=5376) | caught 52%, false 55%, 0.10 mm (n=5319) |
| 0-24 h | caught 36%, false 44%, 0.16 mm (n=1860) | caught 63%, false 33%, 0.14 mm (n=918) | caught 91%, false 62%, 0.19 mm (n=1898) | caught 59%, false 48%, 0.15 mm (n=1884) |
| 25-48 h | caught 10%, false 73%, 0.08 mm (n=1674) | caught 61%, false 50%, 0.12 mm (n=828) | caught 93%, false 61%, 0.13 mm (n=1716) | caught 51%, false 56%, 0.11 mm (n=1695) |
| 49-72 h | caught 11%, false 60%, 0.02 mm (n=1539) | caught 33%, false 70%, 0.04 mm (n=760) | caught 72%, false 82%, 0.05 mm (n=1762) | caught 12%, false 92%, 0.03 mm (n=1740) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.23 mm (n=13020) | caught 44%, false 35%, 0.21 mm (n=6420) | caught 78%, false 52%, 0.23 mm (n=13825) | caught 45%, false 41%, 0.22 mm (n=13655) |
| 0-24 h | caught 38%, false 29%, 0.37 mm (n=4820) | caught 48%, false 26%, 0.33 mm (n=2380) | caught 81%, false 43%, 0.33 mm (n=4920) | caught 50%, false 31%, 0.35 mm (n=4880) |
| 25-48 h | caught 17%, false 57%, 0.22 mm (n=4340) | caught 45%, false 40%, 0.19 mm (n=2140) | caught 81%, false 53%, 0.25 mm (n=4460) | caught 45%, false 46%, 0.24 mm (n=4400) |
| 49-72 h | caught 6%, false 80%, 0.05 mm (n=3860) | caught 12%, false 82%, 0.08 mm (n=1900) | caught 52%, false 79%, 0.08 mm (n=4445) | caught 16%, false 79%, 0.06 mm (n=4375) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.88 (-0.9, n=2504) | 1.78 (-1.0, n=1356) | 1.78 (-1.2, n=2840) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
