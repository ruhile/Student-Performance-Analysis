import pandas as pd

def clean_data(df):
    
    # 1. Remove duplicate rows
    df = df.drop_duplicates().copy()

    # 2. Impute missing values
    # Numerical: Mean imputation
    df = df.fillna(df.mean(numeric_only=True))
    # Categorical: Mode imputation
    categorical_cols = df.select_dtypes(exclude=['number']).columns
    for col in categorical_cols:
        if df[col].isnull().any():
            mode_val = df[col].mode()
            if not mode_val.empty:
                df[col] = df[col].fillna(mode_val[0])

    # 3. Handle Outliers (IQR Method - Capping to bounds)
    numerical_cols = df.select_dtypes(include=['number']).columns
    for col in numerical_cols:
        # Skip Grade_Level as it is a categorical grade classification
        if col == 'Grade_Level':
            continue
            
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        # Count outliers before capping
        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
        if not outliers.empty:
            print(f"Found {len(outliers)} outliers in column '{col}'. Capping to range [{lower_bound:.2f}, {upper_bound:.2f}].")
            df[col] = df[col].clip(lower_bound, upper_bound)
            
    return df

def save_processed_data(df, filepath):
    """
    Save the cleaned dataset to the specified CSV filepath.
    """
    df.to_csv(filepath, index=False)
    print(f"Cleaned dataset successfully saved to: {filepath}")
