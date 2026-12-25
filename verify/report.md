# Forecast check

Updated 2026-12-25T20:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.94 (-0.3, n=5144) | 1.07 (+0.1, n=2633) | 2.24 (-1.8, n=5526) | 1.55 (-1.2, n=5148) |
| 0-24 h | 1.76 (-0.3, n=2058) | 0.98 (-0.0, n=1049) | 2.02 (-1.6, n=2104) | 1.28 (-1.0, n=2014) |
| 25-48 h | 2.01 (-0.4, n=1715) | 1.03 (+0.1, n=878) | 2.28 (-1.8, n=1801) | 1.46 (-1.1, n=1671) |
| 49-72 h | 2.13 (-0.1, n=1371) | 1.25 (+0.4, n=706) | 2.46 (-1.9, n=1621) | 2.03 (-1.5, n=1463) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.88 (+1.8, n=1428) | 1.03 (+0.9, n=732) | 1.25 (-1.2, n=1534) | 1.40 (-1.1, n=1431) |
| Sinj | 1.99 (-1.3, n=186) | 1.47 (-0.5, n=96) | 3.13 (-3.1, n=200) | 1.80 (-0.9, n=183) |
| Makarska | 3.04 (-3.0, n=1428) | 1.10 (-0.3, n=732) | 4.58 (-4.6, n=1534) | 2.15 (-2.1, n=1431) |
| Hvar | 0.96 (-0.3, n=1427) | 0.90 (-0.2, n=731) | 1.01 (-0.7, n=1532) | 1.28 (-0.9, n=1430) |
| Komiža | 1.82 (+1.2, n=675) | 1.32 (-0.0, n=342) | 1.72 (+0.9, n=726) | 1.13 (-0.1, n=673) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.18 mm (n=2577) | caught 61%, false 42%, 0.21 mm (n=1258) | caught 90%, false 64%, 0.24 mm (n=2764) | caught 52%, false 55%, 0.19 mm (n=2719) |
| 0-24 h | caught 36%, false 44%, 0.29 mm (n=1028) | caught 63%, false 33%, 0.26 mm (n=502) | caught 91%, false 62%, 0.33 mm (n=1054) | caught 59%, false 48%, 0.27 mm (n=1052) |
| 25-48 h | caught 10%, false 73%, 0.17 mm (n=842) | caught 61%, false 50%, 0.25 mm (n=412) | caught 93%, false 61%, 0.25 mm (n=884) | caught 51%, false 56%, 0.21 mm (n=863) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=707) | caught 33%, false 70%, 0.09 mm (n=344) | caught 72%, false 82%, 0.10 mm (n=826) | caught 12%, false 92%, 0.07 mm (n=804) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.43 mm (n=6780) | caught 45%, false 35%, 0.40 mm (n=3300) | caught 79%, false 52%, 0.43 mm (n=7295) | caught 46%, false 40%, 0.42 mm (n=7155) |
| 0-24 h | caught 39%, false 29%, 0.65 mm (n=2740) | caught 48%, false 26%, 0.59 mm (n=1340) | caught 82%, false 43%, 0.58 mm (n=2810) | caught 51%, false 30%, 0.60 mm (n=2800) |
| 25-48 h | caught 17%, false 57%, 0.42 mm (n=2260) | caught 46%, false 40%, 0.36 mm (n=1100) | caught 83%, false 53%, 0.47 mm (n=2380) | caught 46%, false 45%, 0.45 mm (n=2320) |
| 49-72 h | caught 6%, false 80%, 0.11 mm (n=1780) | caught 14%, false 82%, 0.17 mm (n=860) | caught 56%, false 79%, 0.17 mm (n=2105) | caught 17%, false 79%, 0.13 mm (n=2035) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.97 (-0.6, n=1360) | 1.77 (-0.7, n=732) | 1.79 (-1.1, n=1534) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
