import pandas as pd
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
dataset_path = REPO_ROOT / "data" / "raw" 
df_vehicle_25= pd.read_csv(dataset_path / "dft-road-casualty-statistics-vehicle-2025.csv")
df_vehicle_26= pd.read_csv(dataset_path / "dft-road-casualty-statistics-vehicle-provisional-2026.csv")

df_vehicle_2526 = pd.concat([df_vehicle_25, df_vehicle_26], ignore_index=True)
# Check if all rows are unique
is_unique_row = df_vehicle_2526.duplicated().sum() == 0
print("\n", "All rows unique: ", is_unique_row, "\n")

cols = df_vehicle_2526.columns.tolist()

for each_col in cols:
    # Filter out NaNs and any strings containing "REDACTED" just for this column
    col_data = df_vehicle_2526[each_col].dropna()
    col_data = col_data[~col_data.astype(str).str.contains("REDACTED", regex=False)]
    
    # Compare unique values to remaining non-null/non-redacted values
    is_unique_col = (col_data.nunique() == len(col_data))
    
    if is_unique_col:
        print(f"Column: {each_col}, Is Unique: {is_unique_col}", "\n")
    else:
        print(f"Column: {each_col}, Is not Unique: {is_unique_col}")



is_unique_col = (df_vehicle_2526[cols[0]].dropna().nunique() == df_vehicle_2526[cols[0]].count())


#print(is_unique_collision_index)
