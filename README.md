# Online Resource 2: Aggregate results

*Polarity and temporal localization in cross-context representations of passive auditory intensity responses*

This directory contains the 16 aggregate CSV tables from supplementary material 2. The table names, headers, values and precision match the archived supplement.

Start with `paired_comparisons_max68.csv` for the main feature contrasts, `orientation_max4.csv` for the fixed-dimension polarity control and `split_summary.csv` for sensitivity to participant partitions.

## Table index

### Microstate transfer and temporal controls

| File | Rows | Description |
| --- | ---: | --- |
| [chance_max52.csv](tables/chance_max52.csv) | 52 | Held-out AUC and chance-level tests for all representations and settings. |
| [paired_comparisons_max68.csv](tables/paired_comparisons_max68.csv) | 68 | Paired AUC contrasts, including temporal gains, polarity by time, continuous benchmarks and ERP fusion gains. |
| [time_randomization_max24.csv](tables/time_randomization_max24.csv) | 24 | Actual AUC versus bin-randomized AUC for temporal representations and their ERP fusions. |
| [nuisance_chance_max8.csv](tables/nuisance_chance_max8.csv) | 8 | Chance-level tests for the global and temporal unassigned-sample controls. |
| [nuisance_comparisons_max40.csv](tables/nuisance_comparisons_max40.csv) | 40 | Paired comparisons with the unassigned-sample controls. |

### Fixed-dimension polarity and participant partitions

| File | Rows | Description |
| --- | ---: | --- |
| [orientation_max4.csv](tables/orientation_max4.csv) | 4 | Actual S56 AUC versus trialwise polarity randomization in four settings. |
| [split_results.csv](tables/split_results.csv) | 144 | Aggregate AUCs and contrasts by alternative split, training size, setting and evaluation scope. |
| [split_summary.csv](tables/split_summary.csv) | 72 | Median, range and count above the metric reference across the six permutations. |
| [common_evaluation_budget_changes.csv](tables/common_evaluation_budget_changes.csv) | 48 | Paired changes from 23 training participants, evaluated on the same held-out participants within each permutation. |
| [original_split_anchor.csv](tables/original_split_anchor.csv) | 8 | Original 23/46 split evaluated with 16 or 32 cached trials per class. |

### Time-frequency configuration analysis

| File | Rows | Description |
| --- | ---: | --- |
| [classification_max30.csv](tables/classification_max30.csv) | 30 | Held-out configuration classification accuracy and chance-level tests. |
| [gains_max27.csv](tables/gains_max27.csv) | 27 | Accuracy differences relative to the matched ERP model. |
| [temporal_normalization_max6.csv](tables/temporal_normalization_max6.csv) | 6 | Direct comparisons of temporal and global power, including prestimulus normalization. |
| [ROI_power_max216.csv](tables/ROI_power_max216.csv) | 216 | Paired scalp ROI power contrasts by task, metric, band and temporal bin. |
| [split_half_reliability.csv](tables/split_half_reliability.csv) | 216 | Descriptive split-half correlations and pointwise intervals for the ROI contrasts. |

### Archived trial availability

| File | Rows | Description |
| --- | ---: | --- |
| [trial_qc_summary.csv](tables/trial_qc_summary.csv) | 5 | Recorded target triggers and archived accepted trials by event code across 69 participants. |

## Reading the tables

- `Source` and `Target` are the training and evaluation contexts. `Left` is fixed left-ear enhancement and `Random` is randomized ear enhancement. `Raw` denotes the analysis without trialwise prestimulus baseline subtraction. `BaselineCorrected` denotes its baseline-corrected counterpart.
- The main transfer task predicts standards versus deviants and reports participant-averaged AUC. The separate configuration task reports accuracy on a 0 to 1 scale. Multiply accuracy or accuracy differences by 100 for percent or percentage points, respectively.
- `CI95Low` and `CI95High` are pointwise intervals where supplied. `SimultaneousLow` and `SimultaneousHigh` are simultaneous intervals. `RandomizedP025` and `RandomizedP975` in the timing control are quantiles of the randomized decoding distribution. `RawP` is unadjusted and `Max…P` or `AdjustedP` applies to the stated test family.
- `AllHeldOut` uses the complementary participants in each split. `Common23` uses a common set of 23 evaluation participants across training sizes within a permutation. `Split` labels permutations. Comparisons across partitions reuse the same cohort.
- `PooledNotInAcceptedPoolPercent` is the percentage of recorded target triggers absent from the archived accepted pool. It does not isolate artifact rejection.

The directory contains aggregate results at the condition, model, contrast or partition level. Participant-level records, EEG, per-trial predictions and model caches are outside its scope.
