# Descriptive Statistics CSV Files Summary

## 📊 Generated Descriptive Statistics CSV Files

This document lists all the descriptive statistics CSV files that were generated from the hypothesis testing framework, equivalent to the output of `framework.generate_descriptive_statistics()` in your Jupyter notebook.

---

## 📋 Generated CSV Files

### 1. **descriptive_statistics_overall.csv**
- **Content**: Overall summary statistics for all variables in the dataset
- **Format**: Standard pandas describe() output
- **Statistics**: count, mean, std, min, 25%, 50%, 75%, max
- **Variables**: All 20 variables including derived indices and interaction terms
- **File Size**: 2.4 KB

**Key Insights:**
- **Total Observations**: 48 (6 countries × 8 years)
- **Missing Data**: ICO_percent (7 missing), NRB_count (14 missing)
- **Scale Variations**: EBC (0.077-608.543M), VC (24.4-311,767M), ICO (0.5-47%)

### 2. **descriptive_statistics_by_country.csv**
- **Content**: Country-specific summary statistics
- **Format**: Grouped by country with mean, std, min, max for key variables
- **Countries**: China, Germany, India, Nigeria, United Kingdom, United States
- **Variables**: EBC, ICO, VC, GDP Growth, NRB Count, Employment Growth, Legal Framework
- **File Size**: 1.8 KB

**Key Insights:**
- **US**: Highest VC funding (mean: 159,846M), highest NRB count (818,271)
- **Nigeria**: Lowest EBC (0.088M), highest ICO (38.8%), zero legal framework scores
- **India**: Highest legal framework scores (mean: 6.04), moderate funding levels
- **UK**: Highest EBC funding (522M), moderate other indicators

### 3. **correlation_matrix.csv**
- **Content**: Correlation matrix between key variables
- **Format**: 7×7 matrix with correlation coefficients
- **Variables**: EBC, ICO, VC, GDP Growth, NRB Count, Employment Growth, Legal Framework
- **File Size**: 539 bytes

**Key Correlations:**
- **Strong Positive**: EBC ↔ NRB (0.897)
- **Strong Negative**: ICO ↔ Legal Framework (-0.517)
- **Moderate Positive**: VC ↔ NRB (0.579), GDP ↔ Employment (0.493)
- **Weak/No**: Most other correlations are weak or negligible

### 4. **variable_summary_statistics.csv**
- **Content**: Detailed variable-by-variable analysis
- **Format**: One row per variable with comprehensive statistics
- **Statistics**: Count, Mean, Std, Min, Q25, Median, Q75, Max, Missing Values, Missing Percentage
- **Variables**: 7 key variables
- **File Size**: 597 bytes

**Key Insights:**
- **Missing Data**: ICO (14.6% missing), NRB (29.2% missing)
- **Complete Data**: EBC, VC, GDP, Employment, Legal Framework (no missing values)
- **Variable Ranges**: Wide variation in funding levels across countries

### 5. **time_series_summary_by_year.csv**
- **Content**: Yearly trends and patterns
- **Format**: Grouped by year with mean and std for key variables
- **Time Period**: 2017-2024 (8 years)
- **Variables**: EBC, ICO, VC, GDP Growth, NRB Count, Employment Growth, Legal Framework
- **File Size**: 1.1 KB

**Key Insights:**
- **Temporal Patterns**: Yearly variations in funding and economic indicators
- **Trend Analysis**: Changes in funding mechanisms over time
- **Volatility**: Standard deviations show year-to-year variability

---

## 🔍 Key Findings from Descriptive Statistics

### **Funding Patterns:**
- **EBC**: Highly concentrated in UK (522M) and US (322M)
- **ICO**: Nigeria leads (38.8%), followed by India (16.2%)
- **VC**: US dominates (159,846M), others much lower

### **Economic Indicators:**
- **GDP Growth**: China highest (5.5%), Germany lowest (0.7%)
- **Employment**: India highest (1.1%), UK negative (-0.04%)
- **NRB Count**: US highest (818K), Germany lowest (75K)

### **Legal Framework:**
- **India**: Highest scores (6.04)
- **Nigeria**: Zero scores throughout period
- **Developed Economies**: Moderate, stable scores (4.0-4.4)

### **Correlation Insights:**
- **EBC and NRB**: Very strong positive correlation (0.90)
- **ICO and Legal Framework**: Strong negative correlation (-0.52)
- **GDP and Employment**: Moderate positive correlation (0.49)

---

## 📊 Data Quality Assessment

### **Missing Data:**
- **ICO_percent**: 7 missing values (14.6%)
- **NRB_count**: 14 missing values (29.2%)
- **Other Variables**: Complete data

### **Data Distribution:**
- **EBC**: Highly skewed (mean: 151M, median: 30M)
- **VC**: Extremely skewed (mean: 42,696M, median: 3,431M)
- **ICO**: Moderately skewed (mean: 12.8%, median: 9.0%)

### **Scale Variations:**
- **Funding Levels**: Vary by orders of magnitude across countries
- **Economic Indicators**: More consistent across countries
- **Legal Framework**: Binary pattern (Nigeria vs. others)

---

## 🛠️ Usage Guidelines

### **For Analysis:**
- Use overall statistics for general dataset understanding
- Use country statistics for cross-country comparisons
- Use correlation matrix for relationship analysis
- Use variable summary for data quality assessment
- Use time series for trend analysis

### **For Presentations:**
- Country statistics useful for country-specific discussions
- Correlation matrix for relationship visualization
- Overall statistics for dataset overview

### **For Publications:**
- All files suitable for academic papers
- Clear variable names and consistent formatting
- Comprehensive coverage of descriptive statistics

---

## 🔧 Generation Script

These CSV files were generated using `generate_descriptive_statistics_csv.py`, which:
- Loads and cleans all hypothesis datasets
- Generates comprehensive descriptive statistics
- Exports results to multiple CSV files
- Maintains data integrity and formatting

### **To Regenerate Statistics:**
```bash
python generate_descriptive_statistics_csv.py
```

---

## 📈 Comparison with Notebook Output

These CSV files provide the same information as:
```python
Stats = framework.generate_descriptive_statistics()
print(Stats)
```

But in structured, machine-readable CSV format that can be:
- Imported into other analysis tools
- Used in presentations and publications
- Easily manipulated and filtered
- Shared with collaborators

---

**Note**: All CSV files maintain the same data integrity and statistical accuracy as the original notebook output, but now provide structured, exportable formats for further analysis and reporting.
