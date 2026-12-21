# Forecast check

Updated 2026-12-21T18:02Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 1.25 (-0.2, n=934) | 0.94 (-0.1, n=516) | 1.47 (-1.2, n=1129) | 1.08 (-0.9, n=835) |
| 0-24 h | 1.10 (-0.1, n=630) | 0.92 (-0.2, n=335) | 1.48 (-1.3, n=698) | 1.01 (-0.9, n=586) |
| 25-48 h | 1.53 (-0.5, n=287) | 0.95 (-0.0, n=164) | 1.46 (-1.1, n=373) | 1.24 (-1.1, n=243) |
| 49-72 h | 2.09 (-1.1, n=17) | 1.06 (-0.0, n=17) | 1.50 (-1.2, n=58) | 1.35 (-1.3, n=6) |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.44 (+1.4, n=261) | 1.31 (+1.3, n=145) | 0.64 (-0.5, n=315) | 0.71 (-0.6, n=234) |
| Sinj | 1.26 (-1.3, n=33) | 0.71 (-0.7, n=19) | 2.51 (-2.5, n=39) | 0.74 (-0.7, n=28) |
| Makarska | 2.01 (-2.0, n=261) | 1.00 (-0.9, n=145) | 3.48 (-3.5, n=315) | 2.02 (-2.0, n=234) |
| Hvar | 0.55 (-0.2, n=260) | 0.54 (-0.4, n=144) | 0.52 (-0.3, n=313) | 0.65 (-0.5, n=233) |
| Komiža | 0.66 (+0.2, n=119) | 0.94 (-0.8, n=63) | 0.69 (+0.4, n=147) | 0.83 (-0.3, n=106) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 28%, false 22%, 0.69 mm (n=334) | caught 63%, false 27%, 0.71 mm (n=146) | caught 93%, false 46%, 0.87 mm (n=422) | caught 61%, false 38%, 0.70 mm (n=381) |
| 0-24 h | caught 37%, false 22%, 0.70 mm (n=260) | caught 62%, false 27%, 0.65 mm (n=118) | caught 94%, false 52%, 0.82 mm (n=301) | caught 60%, false 42%, 0.67 mm (n=284) |
| 25-48 h | caught 6%, false 25%, 0.67 mm (n=74) | caught 65%, false 28%, 0.95 mm (n=28) | caught 92%, false 32%, 1.00 mm (n=116) | caught 62%, false 27%, 0.80 mm (n=95) |
| 49-72 h | – | – | caught 100%, false 40%, 0.54 mm (n=5) | caught –, false –, 0.00 mm (n=2) |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 37%, false 15%, 1.66 mm (n=1040) | caught 59%, false 18%, 1.61 mm (n=460) | caught 87%, false 25%, 1.46 mm (n=1280) | caught 58%, false 21%, 1.55 mm (n=1170) |
| 0-24 h | caught 40%, false 15%, 1.65 mm (n=760) | caught 55%, false 16%, 1.69 mm (n=350) | caught 85%, false 24%, 1.38 mm (n=855) | caught 56%, false 20%, 1.51 mm (n=820) |
| 25-48 h | caught 26%, false 17%, 1.69 mm (n=280) | caught 76%, false 25%, 1.33 mm (n=110) | caught 90%, false 26%, 1.70 mm (n=400) | caught 62%, false 22%, 1.70 mm (n=340) |
| 49-72 h | – | – | caught 100%, false 75%, 0.49 mm (n=25) | caught 0%, false 100%, 0.09 mm (n=10) |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| 11.6 (-8.8, n=5) | 5.8 (-2.5, n=5) | 10.2 (+6.8, n=5) | 7.9 (-3.9, n=5) |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.27 (-0.1, n=261) | 2.18 (-0.4, n=145) | 2.83 (-2.0, n=315) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
