# Forecast check

Updated 2026-12-20T21:26Z. Measurements since 2026-12-18T16:00Z. Times UTC.

## Temperature (°C), all towns

Mean absolute error (bias: + too warm, number of compared hours).

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | 0.99 (+0.2, n=395) | 0.92 (-0.3, n=228) | 1.54 (-1.4, n=492) | 0.91 (-0.7, n=328) |
| 0-24 h | 0.96 (+0.2, n=350) | 0.92 (-0.3, n=195) | 1.58 (-1.5, n=390) | 0.92 (-0.7, n=306) |
| 25-48 h | 1.20 (+0.5, n=45) | 0.96 (-0.2, n=33) | 1.40 (-1.1, n=102) | 0.78 (-0.3, n=22) |
| 49-72 h | – | – | – | – |

### By town, all lead times

| Town | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| Split | 1.62 (+1.6, n=108) | 1.06 (+1.1, n=63) | 0.80 (-0.7, n=135) | 0.81 (-0.7, n=90) |
| Sinj | 1.23 (-1.2, n=17) | 0.93 (-0.9, n=10) | 2.84 (-2.8, n=19) | 0.73 (-0.6, n=13) |
| Makarska | 1.12 (-1.1, n=108) | 1.17 (-1.1, n=63) | 3.66 (-3.7, n=135) | 1.79 (-1.8, n=90) |
| Hvar | 0.38 (+0.1, n=107) | 0.57 (-0.5, n=62) | 0.52 (-0.5, n=133) | 0.36 (-0.1, n=89) |
| Komiža | 0.57 (+0.4, n=55) | 0.85 (-0.8, n=30) | 0.47 (+0.1, n=70) | 0.50 (+0.3, n=46) |

## Rain each hour, against the rain gauges (Split-Marjan, Makarska)

Measured mm in each hour. caught: of the hours with 0.1 mm or more in the gauge, the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 11%, false 12%, 0.35 mm (n=150) | caught 46%, false 32%, 0.33 mm (n=60) | caught 91%, false 62%, 0.55 mm (n=190) | caught 35%, false 60%, 0.40 mm (n=180) |
| 0-24 h | caught 12%, false 12%, 0.33 mm (n=144) | caught 46%, false 32%, 0.33 mm (n=60) | caught 94%, false 68%, 0.55 mm (n=166) | caught 41%, false 60%, 0.38 mm (n=168) |
| 25-48 h | caught 0%, false –, 0.80 mm (n=6) | – | caught 82%, false 22%, 0.55 mm (n=24) | caught 0%, false –, 0.65 mm (n=12) |
| 49-72 h | – | – | – | – |

## Rain each hour, against the radar over each town

caught: of the hours when the radar showed rain (0.1 mm/h or more), the share the forecast had; false: of the hours the forecast had rain, the share that stayed dry; then the mean error in mm.

| Lead time | ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|---|
| all | caught 17%, false 24%, 1.90 mm (n=375) | caught 32%, false 18%, 1.94 mm (n=150) | caught 72%, false 29%, 1.33 mm (n=480) | caught 34%, false 28%, 1.74 mm (n=450) |
| 0-24 h | caught 18%, false 24%, 1.77 mm (n=360) | caught 32%, false 18%, 1.94 mm (n=150) | caught 73%, false 32%, 1.05 mm (n=420) | caught 37%, false 29%, 1.57 mm (n=420) |
| 25-48 h | caught 7%, false 0%, 4.81 mm (n=15) | – | caught 66%, false 10%, 3.28 mm (n=60) | caught 7%, false 0%, 4.13 mm (n=30) |
| 49-72 h | – | – | – | – |

## Rain in 24 hours, against DHMZ's rain gauges

Each source's last forecast made before the 24 hours began. Mean absolute error in mm (bias: + too wet, number of days x towns). Split uses the gauge at Split airport.

| ALADIN | ICON | ECMWF | DHMZ7d |
|---|---|---|---|
| – | – | – | – |

## Wind speed at Split (m/s), all lead times

| ALADIN | ICON | ECMWF |
|---|---|---|
| 2.39 (-0.6, n=108) | 2.39 (-1.0, n=63) | 3.62 (-3.0, n=135) |

ALADIN wind is the middle of its speed band. Station: Split-Marjan (Split airport when Marjan's wind sensor is out).
