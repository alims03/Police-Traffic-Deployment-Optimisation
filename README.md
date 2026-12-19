# Police-Traffic-Deployment-Optimisation
Data-driven analysis of optimal locations for deployment of police vehicles.

Run `python src/dataset_analysis.py` to screen the collision, casualty, and
vehicle datasets in `data/raw`. The script combines the 2025 and provisional
2026 CSVs and prints a DataFrame with one row per column. It includes data types,
numeric ranges, nulls, missing/unknown and redacted counts, column uniqueness
(excluding null and redacted values), and dataset-level duplicate row counts.
`Column values unique` checks each column independently; `All dataset rows
unique` checks entire rows and is repeated for each column of that dataset.
Missing/unknown counts include empty strings, `NA`, `N/A`, and `-1`, separately
from nulls. The script writes `data/interim/summary.csv` and `main()` returns
the summary DataFrame for further use. Update the filenames when using other years.
