# Data sources and acquisition

## Original archive

Kevin D. Hall. [Effect of Ultra Processed versus Unprocessed Diets on Energy Intake](https://osf.io/rx6vm/). The [Data and SAS Code component](https://osf.io/khqug/) labels the replacement release Update 2. File revision 1 of this replacement was posted 28 January 2021. Accessed 24 December 2026.

The first notebook downloads [ADLDataSAScode2.zip](https://osf.io/download/fsqb7/) from OSF when absent. For a manual or offline run, create `data/raw/`, save the original archive there with this exact name and leave it compressed. An existing file with a different hash is never overwritten. Check the [OSF file metadata](https://api.osf.io/v2/files/6012eb8bdd222502a058d064/) before adapting the analysis to a new release.

- Size 268,229 bytes
- SHA-256 `c941c1cd33abb0cf17fb982aaec0fb23da034c94e5b86ec949a0e73704a6fbb8`
- Optional background documents include the [study protocol](https://osf.io/3bjxv/), [OSF update note](https://api.osf.io/v2/wikis/8g7v5/content/) and [meal correction](https://doi.org/10.1016/j.cmet.2020.08.014).

| Member | Fields and use |
| --- | --- |
| dailyintake.sas7bdat | StudyID, DietOrder, Period, Day, DaysOnDiet and EI. EI is daily intake including snacks, in kcal/day. |
| baseline.sas7bdat | Age in years, BMI in kg/m² and Sex. The source abbreviates female as Fema. |
| intakebymeal.sas7bdat | StudyID, Day, Period, Meal and EI for meal reconciliation only. |
| dlw.sas7bdat | subID, Diet and AveEI, the ancillary subset's recorded dietary means. |
| ADLDocumentation1.sas | Reference for model terms and the time window in the archived program. No execution required. |

PROC denotes the ultra-processed diet and UNPROC the unprocessed diet. DietOrder PU indicates ultra-processed first, UP unprocessed first. Study days 1–14 and 15–28 define chronological periods 1 and 2. The analysis reads SAS records directly from the archive and generates private working tables locally.

## Citation benchmarks

`benchmarks.csv` contains the numerical results used for source checks, transcribed from Hall et al. (2019), Figure 2 and Table 2, and the [ClinicalTrials.gov primary outcome](https://clinicaltrials.gov/api/v2/studies/NCT03407053) on 24 December 2026. Empty fields were not used. Registry values are the reported means and standard errors. Their displayed difference is arithmetic on rounded means, not an independently reported contrast.

No raw archive or participant-level data are distributed. The source project did not specify a reuse licence at retrieval. Review the current source terms before redistributing data.
