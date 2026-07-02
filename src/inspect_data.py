import pandas as pd

def inspect_data(df):
    print(df.head())
    print(df.info())
    print(df.describe())
    print(df.shape)
    
    # Also print null and duplicate values
    print("\nNull values count:")
    print(df.isnull().sum())
    
    print("\nDuplicate values count:")
    print(df.duplicated().sum())
