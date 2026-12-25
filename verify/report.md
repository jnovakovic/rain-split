# Forecast check

Updated 2026-12-25T06:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.96 (-0.3, n=4436) | 1.08 (+0.2, n=2279) | 2.20 (-1.7, n=4810) | 1.53 (-1.2, n=4413) |
| 0-24 h | 1.76 (-0.2, n=1822) | 0.98 (+0.0, n=931) | 1.97 (-1.6, n=1892) | 1.25 (-1.0, n=1778) |
| 25-48 h | 2.03 (-0.4, n=1479) | 1.03 (+0.2, n=760) | 2.24 (-1.8, n=1565) | 1.45 (-1.1, n=1435) |
| 49-72 h | 2.20 (-0.1, n=1135) | 1.32 (+0.6, n=588) | 2.46 (-1.9, n=1353) | 2.05 (-1.5, n=1200) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.91 (+1.9, n=1248) | 1.09 (+1.0, n=642) | 1.17 (-1.1, n=1351) | 1.34 (-1.0, n=1244) |
| Sinj | 1.96 (-1.0, n=150) | 1.46 (-0.3, n=78) | 2.84 (-2.8, n=165) | 1.83 (-0.7, n=146) |
| Makarska | 2.97 (-3.0, n=1248) | 1.09 (-0.2, n=642) | 4.46 (-4.5, n=1351) | 2.06 (-2.0, n=1244) |
| Hvar | 1.01 (-0.3, n=1247) | 0.90 (-0.1, n=641) | 1.02 (-0.7, n=1349) | 1.30 (-0.9, n=1243) |
| Komiža | 1.94 (+1.2, n=543) | 1.37 (+0.1, n=276) | 1.87 (+0.9, n=594) | 1.19 (-0.2, n=536) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 26%, false 51%, 0.21 mm (n=2217) | caught 61%, false 42%, 0.24 mm (n=1078) | caught 90%, false 64%, 0.27 mm (n=2398) | caught 52%, false 55%, 0.22 mm (n=2345) |
| 0-24 h | caught 36%, false 44%, 0.33 mm (n=908) | caught 63%, false 33%, 0.29 mm (n=442) | caught 91%, false 62%, 0.37 mm (n=944) | caught 59%, false 48%, 0.30 mm (n=932) |
| 25-48 h | caught 10%, false 73%, 0.19 mm (n=722) | caught 61%, false 50%, 0.29 mm (n=352) | caught 93%, false 61%, 0.28 mm (n=764) | caught 51%, false 56%, 0.24 mm (n=743) |
| 49-72 h | caught 11%, false 60%, 0.04 mm (n=587) | caught 33%, false 70%, 0.11 mm (n=284) | caught 72%, false 82%, 0.12 mm (n=690) | caught 12%, false 92%, 0.08 mm (n=670) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 39%, 0.50 mm (n=5880) | caught 45%, false 35%, 0.47 mm (n=2850) | caught 79%, false 52%, 0.49 mm (n=6380) | caught 46%, false 40%, 0.48 mm (n=6220) |
| 0-24 h | caught 39%, false 29%, 0.73 mm (n=2440) | caught 48%, false 26%, 0.66 mm (n=1190) | caught 82%, false 43%, 0.64 mm (n=2535) | caught 51%, false 30%, 0.68 mm (n=2500) |
| 25-48 h | caught 17%, false 57%, 0.48 mm (n=1960) | caught 46%, false 40%, 0.42 mm (n=950) | caught 83%, false 53%, 0.54 mm (n=2080) | caught 46%, false 45%, 0.52 mm (n=2020) |
| 49-72 h | caught 6%, false 80%, 0.14 mm (n=1480) | caught 14%, false 82%, 0.20 mm (n=710) | caught 56%, false 78%, 0.21 mm (n=1765) | caught 17%, false 79%, 0.15 mm (n=1700) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.9 (-6.7, n=12) | 4.8 (-3.4, n=12) | 6.6 (+0.9, n=12) | 8.4 (-4.6, n=12) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.89 (-0.4, n=1195) | 1.71 (-0.5, n=642) | 1.74 (-0.9, n=1351) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
