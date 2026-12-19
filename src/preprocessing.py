import warnings

from numpy import astype, dtype
import pandas as pd
import dataset_analysis    

for dataset_type in dataset_analysis.DATASET_TYPES:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", Warning)
        df = dataset_analysis.load_dataset(dataset_type)
        print("\n", dataset_type, "\n")
        constant_columns = df.columns[df.nunique(dropna=False) <= 1].tolist()
        print(constant_columns)
    
    summary = dataset_analysis.quality_assessment(dataset_type, df)
    for column in summary.loc[summary["Mixed dtype"], "Column"]:
        df[column] = df[column].astype("string")



"""def missing_values(df):
    return df.isnull().sum()"""








