# Forecast check

Updated 2027-01-01T14:01Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 2.09 (-0.1, n=12018) | 1.17 (+0.1, n=6083) | 2.35 (-1.8, n=12723) | 1.57 (-1.1, n=12331) |
| 0-24 h | 2.01 (-0.2, n=4353) | 1.13 (+0.1, n=2199) | 2.23 (-1.7, n=4409) | 1.30 (-0.9, n=4314) |
| 25-48 h | 2.10 (-0.2, n=4015) | 1.15 (+0.1, n=2028) | 2.37 (-1.8, n=4101) | 1.41 (-1.0, n=3971) |
| 49-72 h | 2.18 (-0.0, n=3650) | 1.24 (+0.2, n=1856) | 2.47 (-1.9, n=4213) | 2.02 (-1.5, n=4046) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 2.18 (+2.2, n=3353) | 0.96 (+0.7, n=1698) | 1.58 (-1.5, n=3548) | 1.45 (-1.2, n=3444) |
| Sinj | 2.38 (-0.6, n=424) | 2.13 (+0.1, n=216) | 3.37 (-2.5, n=454) | 2.25 (-0.1, n=430) |
| Makarska | 3.11 (-3.1, n=3353) | 1.37 (-0.1, n=1698) | 4.42 (-4.4, n=3548) | 2.15 (-2.1, n=3444) |
| Hvar | 1.07 (-0.1, n=3328) | 1.01 (+0.0, n=1685) | 1.20 (-0.5, n=3521) | 1.24 (-0.8, n=3418) |
| Komiža | 1.81 (+1.4, n=1560) | 1.29 (-0.2, n=786) | 1.75 (+0.7, n=1652) | 1.07 (-0.1, n=1595) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 59%, 0.10 mm (n=6439) | caught 66%, false 54%, 0.11 mm (n=3190) | caught 92%, false 76%, 0.19 mm (n=6792) | caught 57%, false 62%, 0.10 mm (n=6745) |
| 0-24 h | caught 41%, false 50%, 0.15 mm (n=2314) | caught 65%, false 42%, 0.14 mm (n=1146) | caught 92%, false 70%, 0.23 mm (n=2346) | caught 60%, false 51%, 0.14 mm (n=2340) |
| 25-48 h | caught 25%, false 67%, 0.09 mm (n=2130) | caught 67%, false 58%, 0.13 mm (n=1056) | caught 94%, false 73%, 0.19 mm (n=2172) | caught 55%, false 59%, 0.10 mm (n=2151) |
| 49-72 h | caught 53%, false 68%, 0.05 mm (n=1995) | caught 67%, false 73%, 0.06 mm (n=988) | caught 86%, false 87%, 0.13 mm (n=2274) | caught 48%, false 84%, 0.07 mm (n=2254) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 34%, false 36%, 0.21 mm (n=16435) | caught 41%, false 39%, 0.20 mm (n=8130) | caught 77%, false 55%, 0.24 mm (n=17365) | caught 46%, false 43%, 0.21 mm (n=17220) |
| 0-24 h | caught 38%, false 28%, 0.33 mm (n=5955) | caught 44%, false 29%, 0.31 mm (n=2950) | caught 79%, false 46%, 0.32 mm (n=6040) | caught 49%, false 33%, 0.31 mm (n=6020) |
| 25-48 h | caught 26%, false 45%, 0.21 mm (n=5480) | caught 41%, false 42%, 0.18 mm (n=2710) | caught 79%, false 55%, 0.26 mm (n=5600) | caught 46%, false 45%, 0.22 mm (n=5540) |
| 49-72 h | caught 33%, false 45%, 0.08 mm (n=5000) | caught 31%, false 57%, 0.10 mm (n=2470) | caught 68%, false 69%, 0.13 mm (n=5725) | caught 42%, false 58%, 0.09 mm (n=5660) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 8.5 (-3.7, n=16) | 4.5 (-1.8, n=16) | 7.9 (+3.7, n=16) | 7.6 (-2.8, n=16) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 1.93 (-0.6, n=3130) | 1.80 (-0.9, n=1698) | 1.85 (-1.3, n=3548) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
