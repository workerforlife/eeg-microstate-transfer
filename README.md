# EEG microstate transfer in passive auditory oddball

Analysis code for *Polarity and temporal localization in cross-context representations of passive auditory intensity responses*. The project compares whole-window and time-binned microstate occupancy, signed and unsigned features, continuous spatial similarity, and matched ERP summaries across auditory intensity contexts.

| Module | Contents |
| --- | --- |
| `microstate_temporal_encoding_20261104` | Feature construction, ridge decoding, timing randomization, model contrasts, and figures |
| `microstate_polarity_split_20261201` | Within-trial polarity randomization, participant-partition sensitivity, and figures |
| `left_random_time_frequency_20261110` | Spectral features, configuration decoding, power contrasts, and figures |
| `qc_summary.py` | Aggregate trial availability from archived quality and event tables |

## Setup

Use Python 3.11 and install the analysis dependencies in an isolated environment.

```bash
python -m pip install -r requirements.txt
python microstate_polarity_split_20261201/run_analysis.py --help
python left_random_time_frequency_20261110/code/decode.py --help
python qc_summary.py --help
```

## Inputs and run order

The repository distributes code and protocol settings. Full study fits require authorized trial caches, source maps, training assignments and the historical input adapters. Point `EEG_STUDY_WORKSPACE` to that workspace. Required layouts and the original analysis settings are documented in the `PROTOCOL.json` files and the relevant `common.py` loader. Generated outputs go into each analysis directory and are excluded by the Git ignore rules.

1. In `microstate_temporal_encoding_20261104/code`, run `prepare.py`, `decode.py`, `time_randomization.py`, `nuisance.py`, `inference.py`, and `nuisance_inference.py`. Use `verify.py` and `figures.py` to check outputs and plot them. This stage reads the precomputed source-only features, EEG caches and permutation inputs from the authorized workspace.
2. Run `microstate_polarity_split_20261201/run_analysis.py` with `orientation`, `Raw`, `BaselineCorrected`, and `summarize`, in that order. The orientation stage reuses outputs from step 1. Repartitioning also requires the source-only template-fitting adapter and the corresponding MNE and Pycrostates environment in the authorized workspace.
3. In `left_random_time_frequency_20261110/code`, run `prepare.py`, `decode.py build`, `decode.py infer`, `inference.py`, and `measurement.py`. Preparation uses the historical same-ear context reader and trial caches. The module-level computation helpers can be imported with the dependencies above.

The research data and generated result files have a separate access policy. Use the corresponding study materials and authorized contact route for questions about access.

## License

The source code in this repository is distributed under the MIT License.
