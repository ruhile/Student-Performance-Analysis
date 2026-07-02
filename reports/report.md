# Student Performance Analysis Report

---

## 1. Dataset Overview
This Exploratory Data Analysis (EDA) project works with a mock dataset containing student academic records. The raw dataset records student demographics, attendance rates, weekly study hours, and academic grades across three primary subjects: Math, Reading, and Writing. The dataset was designed with intentional inconsistencies (such as duplicate entries and missing values) to test the robustness of a cleaning and inspection pipeline.

---

## ↓

## 2. Data Cleaning
The data cleaning step is crucial for preparing the dataset for accurate descriptive analysis. The pipeline performs the following steps:
1. **Deduplication:** Identifies and drops duplicate rows.
   - *Result:* Removed **2 duplicate rows** (duplicate entries for student IDs `S003` and `S009` were deleted), reducing the row count from 20 to 18.
2. **Missing Values Imputation:**
   - *Numerical columns:* Replaced empty/null values with the column mean.
     - `Study_Hours_Per_Week`: 1 missing value filled with column mean `10.97`
     - `Attendance_Rate`: 1 missing value filled with column mean `91.68`
     - `Math_Score`: 1 missing value filled with column mean `77.59`
   - *Categorical columns:* Configured to automatically impute nulls with the column mode.
3. **Outlier Screening:** Programmatically scanned numeric columns using the Interquartile Range (IQR) method and capped values outside the boundary $[Q1 - 1.5 \times \text{IQR}, Q3 + 1.5 \times \text{IQR}]$ to avoid skewing. No extreme outliers were present in this specific mock set.

---

## ↓

## 3. Analysis
Following cleaning, descriptive calculations were performed on the 18 valid student records:

### 3.1. Average Scores
- **Math Score:** 77.6
- **Reading Score:** 77.9
- **Writing Score:** 78.2

### 3.2. Highest Scores
- **Math Score:** 98
- **Reading Score:** 97
- **Writing Score:** 99

### 3.3. Lowest Scores
- **Math Score:** 50
- **Reading Score:** 55
- **Writing Score:** 52

---

## ↓

## 4. Visualizations
The pipeline automatically generated and saved 5 charts to the `images/` directory:
- **`histogram.png`**: Plots the frequency distribution of Math scores.
- **`heatmap.png`**: Visualizes the Pearson correlation coefficients between numerical variables.
- **`pairplot.png`**: Illustrates pairwise relationships across academic scores and study hours.
- **`boxplot.png`**: Represents the distribution of Math grades grouped by Parental Support level.
- **`scatterplot.png`**: Maps weekly study hours against Math scores.

---

## ↓

## 5. Insights
- **Parental Influence:** Grouping the grades by parental support shows a dramatic impact on student performance.
  - **High Support:** Averages a Math score of **90.9**, Reading of **89.7**, and Writing of **92.0**.
  - **Low Support:** Averages a Math score of **58.8**, Reading of **61.8**, and Writing of **59.5**.
- **Attendance & Study Hours:** Descriptive correlation matrices show a very high positive association between a student's attendance rate, study hours, and academic test scores.
- **Subject-wise Performance:** Students show higher average achievement and consistency in Writing and Reading compared to Mathematics.

---

## ↓

## 6. Conclusion
This Exploratory Data Analysis project successfully demonstrates how behavioral factors like study hours, class attendance, and parental involvement heavily impact student academic outcomes. By implementing a clean data processing pipeline, the project ensures that clean, deduplicated, and imputed records are available for any downstream statistical modeling.
