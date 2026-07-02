import os
import sys

# Ensure the parent directory of src is in the python path for importing
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils import setup_directories, title
from src.load_data import load_raw_data
from src.inspect_data import inspect_data
from src.clean_data import clean_data, save_processed_data
from src.analyze_data import dataset_summary, calculate_correlations
from src.visualization import (
    plot_histogram,
    plot_heatmap,
    plot_pairplot,
    plot_boxplot,
    plot_scatterplot
)

def main():
    # File paths
    base_dir = r"c:\Users\acer\Desktop\python\Day28\Student-Performance-Analysis"
    raw_csv_path = os.path.join(base_dir, "data", "raw", "students.csv")
    processed_csv_path = os.path.join(base_dir, "data", "processed", "students_clean.csv")
    images_dir = os.path.join(base_dir, "images")
    
    title("STARTING DATA PIPELINE")
    
    # 1. Setup required directories
    setup_directories()
    
    # 2. Load Raw Dataset
    raw_df = load_raw_data(raw_csv_path)
    
    # 3. Inspect Raw Dataset
    inspect_data(raw_df)
    
    # 4. Clean Raw Dataset
    clean_df = clean_data(raw_df)
    
    # 5. Save Cleaned Dataset
    save_processed_data(clean_df, processed_csv_path)
    
    # 6. Inspect Cleaned Dataset
    inspect_data(clean_df)
    
    # 7. Analyze Dataset
    dataset_summary(clean_df)
    calculate_correlations(clean_df)
    
    # 8. Generate Visualizations
    print("\nGenerating charts...")
    plot_histogram(clean_df)
    plot_heatmap(clean_df)
    plot_pairplot(clean_df)
    plot_boxplot(clean_df)
    plot_scatterplot(clean_df)
    
    title("PIPELINE COMPLETED SUCCESSFULLY")

if __name__ == "__main__":
    main()
