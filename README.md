# Grid voltage analysis

Pierre Haessig, October 2025

This repository contains:

- a record of **actual three-phase grid voltage**
- an **analysis of the harmonics** of one phase voltage (Python+Scipy)

The code and the data is openly available under a [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.

## Grid voltage records

Records of actual grid voltage at [CentraleSupélec, Rennes campus](https://www.centralesupelec.fr/campus/rennes), as seen through a 12 V transformer.

Files available in [data](data) folder as CSV.

Example file content ([Grid_volt_3ph_2025-10-08.csv](data/Grid_volt_3ph_2025-10-08.csv)):

- two lines of comment 
- 1 header line
- 5000 rows of data

```
Three-phase voltage record (2025-10-08)
Decimated record (n_decim = 1000, f_decim = 100.0 kHz)
t_sec,V1,V2,V3
-0.02500,-21.02044,11.22374,9.44909
-0.02499,-21.01226,11.17632,9.52264
...
```

### Record procedure description

- voltage measured at the output of a 12V three-phase transformer (i.e. about 15.4 Vrms in open circuit condition)
- directly connected to a Siglent 200 MHz oscilloscope → acquisition at 100 Msamples/s
- recorded for 50 ms (i.e. 2.5 electric periods)

### Record preprocessing: decimation

Raw 100 Hz data is decimated (downsampled) down to 100 kHz . In particular, this removes the high frequency noise due to the antialiasing low pass filter used before decimation.

See notebook [Scope data preprocess.ipynb](Scope%20data%20preprocess.ipynb) for data preprocessing code logic. Final version of the preprocessing code is in the [scope_data_preprocess.py](scope_data_preprocess.py) script variant.

To avoid overload this repo with the 160 MB/channel CSV files of the raw record, only the decimated data is version controlled. Still, full resolution 100 MHz raw data is available upon request.

### List of records

List of records:

- 8 October 2025: three-phase record
- 20 October 2025: only one phase

Notice that the harmonic content is slightly different

![Three-phase grid voltage record from 2025-10-08](Grid_volt_3ph_2025-10-08.png)

![Grid_volt_2025-10-20](Grid_volt_2025-10-20.png)

## Harmonics analysis

A least square fitting method (i.e. no FFT) is used to estimate the harmonic content. 

Findings (for both records):

- dominant harmonic ranks are 5 and 7
  - these harmonics are always close to out of phase (ϕ = -180 ± 35 °), thus giving a flattened top to the phase-to-neutral wave

- then comes rank 3
- all others (2, 9, 11, 13...) are below 0.22%

See code and results in [Voltage harmonics estimation.ipynb](Voltage%20harmonics%20estimation.ipynb) notebook.

See tables for detailed harmonic analysis:

- 8 October 2025: [Grid_harmonics_2025-10-08.csv](Grid_harmonics_2025-10-08.csv)
- 20 October 2025:  [Grid_harmonics_2025-10-20.csv](Grid_harmonics_2025-10-20.csv) 

![Grid_harmonics_decomp_2025-10-08](Grid_harmonics_2025-10-08_V1.png)