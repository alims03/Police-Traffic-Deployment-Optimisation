import pandas as pd
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
dataset_path = REPO_ROOT / "data" / "raw" 
df_collision_25= pd.read_csv(dataset_path / "dft-road-casualty-statistics-collision-2025.csv")
df_collision_26= pd.read_csv(dataset_path / "dft-road-casualty-statistics-collision-provisional-2026.csv")

combined_df = pd.concat([df_collision_25, df_collision_26], ignore_index=True)
# Check if all rows are unique
is_unique_row = combined_df.duplicated().sum() == 0
print("\n", "All rows unique: ", is_unique_row, "\n")

cols = combined_df.columns.tolist()

for each_col in cols:
    # Filter out NaNs and any strings containing "REDACTED" just for this column
    col_data = combined_df[each_col].dropna()
    col_data = col_data[~col_data.astype(str).str.contains("REDACTED", regex=False)]
    
    # Compare unique values to remaining non-null/non-redacted values
    is_unique_col = (col_data.nunique() == len(col_data))
    
    if is_unique_col:
        print(f"Column: {each_col}, Is Unique: {is_unique_col}", "\n")
    else:
        print(f"Column: {each_col}, Is not Unique: {is_unique_col}")



is_unique_col = (combined_df[cols[0]].dropna().nunique() == combined_df[cols[0]].count())


#print(is_unique_collision_index)
