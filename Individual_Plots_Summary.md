# Individual Visualization Plots Summary

## 📊 Generated Individual PNG Files

This document lists all the individual visualization plots that were extracted from the main `hypothesis_testing_results.png` file and saved as separate high-resolution PNG files.

---

## 🎯 Hypothesis Testing Plots

### 1. **H1_EBC_GDP_Growth.png**
- **Content**: Scatter plot showing the relationship between Equity-Based Crowdfunding (EBC) and GDP Growth Rate
- **X-axis**: EBC (Millions USD)
- **Y-axis**: GDP Growth Rate (%)
- **Countries**: China, Germany, India, Nigeria, United Kingdom, United States
- **Key Insight**: Nigeria shows the strongest positive relationship (significant at p < 0.05)

### 2. **H2_ICO_Newly_Registered_Businesses.png**
- **Content**: Scatter plot showing the relationship between Initial Coin Offerings (ICO) and Newly Registered Businesses
- **X-axis**: ICO (%)
- **Y-axis**: Newly Registered Businesses (count)
- **Countries**: China, Germany, India, Nigeria, United Kingdom, United States
- **Key Insight**: US and Nigeria show significant positive relationships

### 3. **H3_VC_Employment_Growth.png**
- **Content**: Scatter plot showing the relationship between Venture Capital (VC) and Employment Growth Rate
- **X-axis**: Venture Capital (Millions USD)
- **Y-axis**: Employment Growth Rate (%)
- **Countries**: China, Germany, India, Nigeria, United Kingdom, United States
- **Key Insight**: Limited significant relationships, UK shows marginally significant negative effect

---

## 📈 Supporting Visualizations

### 4. **Legal_Framework_Distribution.png**
- **Content**: Box plot showing the distribution of Legal Framework scores by country
- **X-axis**: Countries (excluding Nigeria due to zero scores)
- **Y-axis**: Legal Framework Score
- **Key Insight**: India and China have the highest legal framework scores

### 5. **Innovative_Funding_Trends.png**
- **Content**: Line plot showing innovative funding trends over time (2017-2024)
- **X-axis**: Year
- **Y-axis**: Innovative Funding Index
- **Countries**: China, Germany, India, Nigeria, United Kingdom, United States
- **Key Insight**: US shows dramatic peak in 2021, other countries show minimal activity

### 6. **Correlation_Matrix.png**
- **Content**: Heatmap showing correlations between all key variables
- **Variables**: EBC, ICO, VC, GDP Growth, NRB Count, Employment Growth, Legal Framework
- **Color Scale**: Red (negative) to Blue (positive) correlations
- **Key Insight**: Strong correlations between EBC-NRB (0.90) and ICO-Legal Framework (-0.52)

---

## 📋 File Specifications

### Technical Details
- **Format**: PNG (Portable Network Graphics)
- **Resolution**: 300 DPI (high resolution)
- **Dimensions**: 12x8 inches (scatter plots and line plots), 12x10 inches (correlation matrix)
- **Color Scheme**: Consistent with original analysis (seaborn palette)
- **File Sizes**: 148KB - 256KB each

### File List
```
1. H1_EBC_GDP_Growth.png                    (201 KB)
2. H2_ICO_Newly_Registered_Businesses.png   (178 KB)
3. H3_VC_Employment_Growth.png              (201 KB)
4. Legal_Framework_Distribution.png          (149 KB)
5. Innovative_Funding_Trends.png            (256 KB)
6. Correlation_Matrix.png                    (250 KB)
```

---

## 🔍 Key Findings from Individual Plots

### Hypothesis 1 (EBC → GDP)
- **Nigeria**: Strong positive relationship (β₁ = 163.52, p = 0.042)
- **Other Countries**: No significant relationships
- **Visual Pattern**: Most data clustered at low EBC values, Nigeria shows outlier pattern

### Hypothesis 2 (ICO → NRB)
- **US**: Strong positive relationship (β₁ = 23,442, p = 0.005)
- **Nigeria**: Strong positive relationship (β₁ = 2,839, p = 0.003)
- **Visual Pattern**: US shows highest NRB counts, clear positive trend

### Hypothesis 3 (VC → Employment)
- **UK**: Marginally significant negative relationship (β₁ = -0.0006, p = 0.091)
- **Other Countries**: No significant relationships
- **Visual Pattern**: US dominates VC funding, no clear employment relationship

### Legal Framework Distribution
- **India**: Highest median score (~6.0)
- **China**: High but variable scores (4.7-6.5 range)
- **Developed Economies**: Moderate, stable scores (~4.0-4.5)

### Funding Trends
- **US**: Dramatic peak in 2021 (~90,000 index)
- **China**: Moderate but stable trends
- **Other Countries**: Minimal funding activity

### Correlation Insights
- **Strong Positive**: EBC ↔ NRB (0.90)
- **Strong Negative**: ICO ↔ Legal Framework (-0.52)
- **Moderate Positive**: VC ↔ NRB (0.58), GDP ↔ Employment (0.49)

---

## 📊 Usage Guidelines

### For Presentations
- Use individual plots for focused discussions on specific hypotheses
- High resolution suitable for large displays
- Consistent formatting across all visualizations

### For Publications
- Each plot can be used independently in academic papers
- 300 DPI resolution suitable for print publication
- Clear titles and labels for standalone use

### For Analysis
- Individual plots allow detailed examination of specific relationships
- Correlation matrix useful for understanding variable interactions
- Trend analysis shows temporal patterns in funding

---

## 🛠️ Generation Script

These plots were generated using `generate_individual_plots.py`, which:
- Loads and cleans all hypothesis datasets
- Creates individual high-resolution plots
- Saves each visualization as a separate PNG file
- Maintains consistent styling and formatting

### To Regenerate Plots
```bash
python generate_individual_plots.py
```

---

**Note**: All plots maintain the same data integrity and visual consistency as the original combined visualization, but now provide individual files for focused analysis and presentation purposes.
