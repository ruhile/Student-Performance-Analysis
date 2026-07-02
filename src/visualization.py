import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set global plotting settings
sns.set_theme(style="whitegrid")

def plot_histogram(df):
    """
    Plots a histogram of the Math score column.
    """
    plt.figure(figsize=(8, 5))
    # Support both Math and Math_Score column names
    col = "Math_Score" if "Math_Score" in df.columns else "Math"
    if col in df.columns:
        sns.histplot(df[col], kde=True)
        plt.title(f"Histogram of {col}")
    else:
        print("Math column not found for histogram plotting.")
    plt.tight_layout()
    plt.savefig("images/histogram.png")
    plt.close()
    print("Saved histogram plot to: images/histogram.png")

def plot_heatmap(df):
    """
    Plots a correlation heatmap for numerical columns.
    """
    plt.figure(figsize=(8, 6))
    numeric_df = df.select_dtypes(include=['number'])
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1)
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("images/heatmap.png")
    plt.close()
    print("Saved heatmap plot to: images/heatmap.png")

def plot_pairplot(df):
    """
    Plots a pairplot for key numerical columns.
    """
    # Select columns if they exist
    cols = ['Study_Hours_Per_Week', 'Attendance_Rate', 'Math_Score', 'Reading_Score', 'Writing_Score']
    cols = [c for c in cols if c in df.columns]
    
    hue_col = 'Parental_Support' if 'Parental_Support' in df.columns else None
    
    # sns.pairplot returns a PairGrid object and manages its own figure setup
    g = sns.pairplot(df, vars=cols, hue=hue_col, palette="Set2")
    g.savefig("images/pairplot.png")
    plt.close()
    print("Saved pairplot to: images/pairplot.png")

def plot_boxplot(df):
    """
    Plots a boxplot of Math scores grouped by parental support.
    """
    plt.figure(figsize=(8, 5))
    y_col = "Math_Score" if "Math_Score" in df.columns else "Math"
    x_col = "Parental_Support" if "Parental_Support" in df.columns else None
    
    if y_col in df.columns:
        sns.boxplot(data=df, x=x_col, y=y_col, palette="Set3")
        plt.title(f"Boxplot of {y_col} by {x_col}" if x_col else f"Boxplot of {y_col}")
    else:
        print("Math column not found for boxplot plotting.")
        
    plt.tight_layout()
    plt.savefig("images/boxplot.png")
    plt.close()
    print("Saved boxplot to: images/boxplot.png")

def plot_scatterplot(df):
    """
    Plots a scatterplot of study hours vs math scores.
    """
    plt.figure(figsize=(8, 5))
    x_col = "Study_Hours_Per_Week"
    y_col = "Math_Score" if "Math_Score" in df.columns else "Math"
    hue_col = "Parental_Support" if "Parental_Support" in df.columns else None
    
    if x_col in df.columns and y_col in df.columns:
        sns.scatterplot(data=df, x=x_col, y=y_col, hue=hue_col, s=100)
        plt.title(f"Scatterplot: {x_col} vs {y_col}")
    else:
        print(f"Required columns ({x_col}, {y_col}) not found for scatterplot.")
        
    plt.tight_layout()
    plt.savefig("images/scatterplot.png")
    plt.close()
    print("Saved scatterplot to: images/scatterplot.png")
