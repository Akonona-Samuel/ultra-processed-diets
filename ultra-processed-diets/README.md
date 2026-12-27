# Ultra-Processed Diets and Energy Intake

Magnitude and consistency of within-participant differences in a randomised crossover feeding trial.

This repository contains the code and summary results for an independent secondary analysis of the publicly released daily intake records from a randomised, open-label inpatient crossover trial (NCT03407053; Hall et al., 2019). Twenty adults ate an ultra-processed diet and an unprocessed diet ad libitum for 14 days each. The analysis estimates the mean within-participant difference in energy intake and examines how consistently intake was higher on the ultra-processed diet.

The analysis was not preregistered. It is an independent reanalysis and is not affiliated with the original investigators.

## Summary of results

| Measure | Estimate |
| --- | --- |
| Mean daily energy intake, ultra-processed diet | 2,978.3 kcal/day |
| Mean daily energy intake, unprocessed diet | 2,470.5 kcal/day |
| Mean paired difference (n = 20) | 507.7 kcal/day (95% CI 286.4 to 729.0) |
| Participants with higher mean intake on the ultra-processed diet | 17 of 20 |
| Day pairs with higher intake on the ultra-processed day (mean of participant percentages) | 78.1% (95% bootstrap interval 68.8% to 86.8%) |
| Highest-intake day excluded from each diet | 504.5 kcal/day |
| Final seven days of each diet | 459.0 kcal/day |

The full results, sensitivity analyses and limitations are in the project report and supplementary material, which are available from the [project page](https://akonona-samuel.github.io/Akonona-Samuel/ultra-processed-diets.html).

## Analysis plan

1. **Data checks.** Completeness of the 560 participant-days, duplicate records, agreement of recorded diet with assigned sequence, timing of the diet switch, and reconciliation of daily totals with the 2,240 meal-level records.
2. **Primary analysis.** Per-participant difference in mean daily intake (ultra-processed minus unprocessed), summarised by the mean of the 20 differences with a two-sided paired *t* test and 95% confidence interval (19 degrees of freedom). Leave-one-participant-out estimates were used to assess influence.
3. **Exploratory analysis.** For each participant, the proportion of the 196 cross-diet day pairs in which intake on the ultra-processed day exceeded intake on the unprocessed day, with half weight for ties (an adaptation of the probability of superiority of Vargha and Delaney, 2000). Uncertainty was estimated with a nonparametric bootstrap that resamples participants within dietary sequence (10,000 replicates, fixed seed).
4. **Sensitivity analyses.** Exclusion of each participant's highest-intake day on each diet; restriction to days 8 to 14; reproduction of the final-week window in the archived SAS program; a fixed-effects model with participant, diet and chronological period; sequence-specific contrasts; and a first-period-only comparison with a Welch interval.
5. **Verification.** Comparison of the estimates with the published results and the trial registry entry (`data/benchmarks.csv`).

## Repository structure

```
notebooks/   01_Cohort, 02_Intake_and_consistency, 03_Sensitivity_and_verification, 04_Figures
results/     tables/ (CSV summaries) and figures/ (PDF, PNG, SVG)
data/        README.md (source and acquisition) and benchmarks.csv (published values used for checks)
run.py       Executes the four notebooks in order
```

## Reproducing the analysis

Requirements: Python 3.12 and the packages in `requirements.txt`.

```
python -m pip install -r requirements.txt
python run.py
```

The first notebook downloads the original archive from the Open Science Framework if it is not already present in `data/raw/` and checks it against a recorded SHA-256 hash. For an offline run, see `data/README.md`. A GitHub Actions workflow (`.github/workflows/reproduce.yml`) can be started manually to repeat the run and publish the outputs as an artifact.

Package versions are pinned in `requirements.txt`. The bootstrap uses NumPy's default generator with seed `20261224`.

## Data

No raw archive or participant-level data are distributed in this repository. The source data are the publicly available trial archive (Update 2): Hall, K. D. (2021). *Effect of ultra processed versus unprocessed diets on energy intake* [Data set and statistical code]. Open Science Framework. https://osf.io/rx6vm/. The source project did not specify a reuse licence at retrieval, so the data are not redistributed here. Please consult the current terms on the source page.

## Licence

- Code: [MIT Licence](LICENSE).
- Figures, summary tables and written documentation: [Creative Commons Attribution 4.0 International](LICENSE-CC-BY-4.0.md), unless stated otherwise.

## Citation

If you use this repository, please cite it using the metadata in `CITATION.cff` (GitHub shows a "Cite this repository" option). The archived release is available on Zenodo: [10.5281/zenodo.25699989](https://doi.org/10.5281/zenodo.25699989).

## Author

Samuel Akonona, MPhil Nutrition Candidate, Department of Nutrition and Food Science, University of Ghana. [Portfolio](https://akonona-samuel.github.io/Akonona-Samuel/) · [ORCID](https://orcid.org/0009-0001-7171-6650)

## Reference

Hall, K. D., Ayuketah, A., Brychta, R., et al. (2019). Ultra-processed diets cause excess calorie intake and weight gain: An inpatient randomized controlled trial of ad libitum food intake. *Cell Metabolism, 30*(1), 67 to 77.e3. https://doi.org/10.1016/j.cmet.2019.05.008
