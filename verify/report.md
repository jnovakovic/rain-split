# Forecast check

Updated 2026-12-21T14:31Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.17 (-0.2, n=853) | 0.95 (-0.2, n=471) | 1.45 (-1.2, n=1048) | 1.02 (-0.9, n=757) |
| 0-24 h | 1.04 (-0.1, n=594) | 0.93 (-0.2, n=317) | 1.48 (-1.3, n=671) | 0.97 (-0.8, n=550) |
| 25-48 h | 1.44 (-0.3, n=251) | 0.98 (-0.1, n=146) | 1.42 (-1.1, n=337) | 1.15 (-1.0, n=207) |
| 49-72 h | 2.09 (-1.4, n=8) | 1.32 (-0.4, n=8) | 1.33 (-0.9, n=40) | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.45 (+1.4, n=234) | 1.27 (+1.3, n=130) | 0.65 (-0.5, n=288) | 0.72 (-0.6, n=208) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 1.75 (-1.7, n=234) | 1.07 (-0.9, n=130) | 3.45 (-3.4, n=288) | 1.92 (-1.9, n=208) |
| Hvar | 0.54 (-0.2, n=233) | 0.56 (-0.4, n=129) | 0.51 (-0.3, n=286) | 0.55 (-0.4, n=207) |
| Komiža | 0.66 (+0.2, n=119) | 0.94 (-0.8, n=63) | 0.69 (+0.4, n=147) | 0.83 (-0.3, n=106) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 29%, false 22%, 0.74 mm (n=310) | caught 65%, false 25%, 0.76 mm (n=134) | caught 94%, false 44%, 0.89 mm (n=398) | caught 61%, false 37%, 0.74 mm (n=355) |
| 0-24 h | caught 37%, false 22%, 0.73 mm (n=248) | caught 62%, false 27%, 0.67 mm (n=112) | caught 95%, false 51%, 0.84 mm (n=292) | caught 60%, false 41%, 0.69 mm (n=272) |
| 25-48 h | caught 6%, false 25%, 0.79 mm (n=62) | caught 72%, false 19%, 1.19 mm (n=22) | caught 93%, false 27%, 1.05 mm (n=104) | caught 61%, false 24%, 0.89 mm (n=83) |
| 49-72 h | – | – | caught 100%, false 0%, 0.60 mm (n=2) | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 12%, 1.87 mm (n=920) | caught 59%, false 16%, 1.83 mm (n=400) | caught 87%, false 20%, 1.57 mm (n=1160) | caught 58%, false 17%, 1.74 mm (n=1040) |
| 0-24 h | caught 41%, false 13%, 1.79 mm (n=700) | caught 55%, false 14%, 1.84 mm (n=320) | caught 85%, false 21%, 1.44 mm (n=810) | caught 56%, false 18%, 1.63 mm (n=760) |
| 25-48 h | caught 25%, false 11%, 2.13 mm (n=220) | caught 78%, false 21%, 1.77 mm (n=80) | caught 90%, false 17%, 1.89 mm (n=340) | caught 62%, false 15%, 2.03 mm (n=280) |
| 49-72 h | – | – | caught 100%, false 62%, 0.54 mm (n=10) | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.33 (-0.2, n=234) | 2.29 (-0.5, n=130) | 3.00 (-2.1, n=288) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
