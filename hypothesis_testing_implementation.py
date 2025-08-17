#!/usr/bin/env python3
"""
Comprehensive Hypothesis Testing Implementation
PhD-Level Analysis of Innovative Funding and Entrepreneurial Development

This script implements the complete analytical framework for testing four hypotheses:
1. EBC → GDP Growth Rate
2. ICO → Newly Registered Businesses  
3. VC → Employment Growth Rate
4. Legal Framework Moderation

Author: PhD Student in Data Analytics, Economics, and Statistics
Date: 2024
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class HypothesisTestingFramework:
    """
    Comprehensive framework for testing innovative funding hypotheses
    """
    
    def __init__(self):
        self.data = {}
        self.results = {}
        self.merged_data = None
        
    def load_and_clean_data(self):
        """
        Load and clean all hypothesis datasets
        """
        print("="*60)
        print("COMPREHENSIVE HYPOTHESIS TESTING FRAMEWORK")
        print("="*60)
        print("PhD-Level Analysis of Innovative Funding and Entrepreneurial Development")
        print("="*60)
        
        # Load datasets
        print("Loading and preparing datasets...")
        
        # Hypothesis 1: EBC vs GDP
        h1_data = pd.read_csv('Hypothesis 1-Crowdfunding vs GDP.csv')
        self.data['h1'] = self.clean_hypothesis_1_data(h1_data)
        
        # Hypothesis 2: ICO vs NRB
        h2_data = pd.read_csv('Hypothesis 2-Initial Coin Offering vs Newly Registered Business.csv')
        self.data['h2'] = self.clean_hypothesis_2_data(h2_data)
        
        # Hypothesis 3: VC vs Employment Growth
        h3_data = pd.read_csv('Hypothesis 3-Venture Capitals Vs Emplyment Growth Rate.csv')
        self.data['h3'] = self.clean_hypothesis_3_data(h3_data)
        
        # Hypothesis 4: Legal Framework
        h4_data = pd.read_csv('Hypothesis 4-Government Support Policies to Entrepreneurship.csv')
        self.data['h4'] = self.clean_hypothesis_4_data(h4_data)
        
        print("Data loading completed successfully!")
        
        # Create merged dataset
        print("Creating merged dataset...")
        self.create_merged_dataset()
        print(f"Merged dataset created with {len(self.merged_data)} observations")
        
    def clean_hypothesis_1_data(self, df):
        """
        Clean Hypothesis 1 data (EBC vs GDP)
        """
        # The data is already in flat format, just need to clean column names and convert units
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'EBC_thousands_usd', 'GDP_growth_percent']
        
        # Convert EBC from thousands to millions USD
        df_clean['EBC_millions_usd'] = df_clean['EBC_thousands_usd'] / 1000
        
        # Ensure numeric types
        df_clean['EBC_thousands_usd'] = pd.to_numeric(df_clean['EBC_thousands_usd'], errors='coerce')
        df_clean['GDP_growth_percent'] = pd.to_numeric(df_clean['GDP_growth_percent'], errors='coerce')
        df_clean['EBC_millions_usd'] = pd.to_numeric(df_clean['EBC_millions_usd'], errors='coerce')
        
        return df_clean
    
    def clean_hypothesis_2_data(self, df):
        """
        Clean Hypothesis 2 data (ICO vs NRB)
        """
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'ICO_percent', 'NRB_count']
        
        # Handle N/A values in ICO data
        df_clean['ICO_percent'] = df_clean['ICO_percent'].replace('N/A', np.nan)
        df_clean['ICO_percent'] = pd.to_numeric(df_clean['ICO_percent'], errors='coerce')
        
        # Clean NRB data (remove commas and convert to numeric)
        df_clean['NRB_count'] = df_clean['NRB_count'].astype(str).str.replace(',', '')
        df_clean['NRB_count'] = df_clean['NRB_count'].replace('N/A', np.nan)
        df_clean['NRB_count'] = pd.to_numeric(df_clean['NRB_count'], errors='coerce')
        
        # Create binary ICO presence indicator
        df_clean['ICO_present'] = df_clean['ICO_percent'].notna().astype(int)
        
        return df_clean
    
    def clean_hypothesis_3_data(self, df):
        """
        Clean Hypothesis 3 data (VC vs Employment Growth)
        """
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'VC_millions_usd', 'Employment_growth_percent']
        
        # Ensure numeric types
        df_clean['VC_millions_usd'] = pd.to_numeric(df_clean['VC_millions_usd'], errors='coerce')
        df_clean['Employment_growth_percent'] = pd.to_numeric(df_clean['Employment_growth_percent'], errors='coerce')
        
        return df_clean
    
    def clean_hypothesis_4_data(self, df):
        """
        Clean Hypothesis 4 data (Legal Framework)
        """
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'Legal_Framework_score']
        
        # Ensure numeric types
        df_clean['Legal_Framework_score'] = pd.to_numeric(df_clean['Legal_Framework_score'], errors='coerce')
        
        return df_clean
    
    def create_merged_dataset(self):
        """
        Merge all datasets and create composite variables
        """
        # Start with Hypothesis 1 data
        merged = self.data['h1'].copy()
        
        # Merge with other datasets
        merged = merged.merge(self.data['h2'], on=['Year', 'Country'], how='outer')
        merged = merged.merge(self.data['h3'], on=['Year', 'Country'], how='outer')
        merged = merged.merge(self.data['h4'], on=['Year', 'Country'], how='outer')
        
        # Ensure numeric data types
        numeric_columns = [
            'EBC_thousands_usd', 'EBC_millions_usd', 'GDP_growth_percent',
            'ICO_percent', 'NRB_count', 'ICO_present',
            'VC_millions_usd', 'Employment_growth_percent',
            'Legal_Framework_score'
        ]
        
        for col in numeric_columns:
            if col in merged.columns:
                merged[col] = pd.to_numeric(merged[col], errors='coerce')
        
        # Create composite variables
        merged['Innovative_Funding_Index'] = (
            merged['EBC_millions_usd'].fillna(0) * 0.4 +
            merged['ICO_percent'].fillna(0) * 0.3 +
            merged['VC_millions_usd'].fillna(0) * 0.3
        )
        
        merged['Entrepreneurial_Development_Index'] = (
            merged['GDP_growth_percent'].fillna(0) * 0.4 +
            merged['NRB_count'].fillna(0) / 1000000 * 0.3 +  # Scale NRB to millions
            merged['Employment_growth_percent'].fillna(0) * 0.3
        )
        
        # Standardize variables for interaction terms
        scaler = StandardScaler()
        merged[['EBC_std', 'ICO_std', 'VC_std', 'LF_std']] = scaler.fit_transform(
            merged[['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 'Legal_Framework_score']].fillna(0)
        )
        
        # Create interaction terms
        merged['EBC_LF_interaction'] = merged['EBC_std'] * merged['LF_std']
        merged['ICO_LF_interaction'] = merged['ICO_std'] * merged['LF_std']
        merged['VC_LF_interaction'] = merged['VC_std'] * merged['LF_std']
        
        self.merged_data = merged
        
    def generate_descriptive_statistics(self):
        """
        Generate comprehensive descriptive statistics
        """
        print("\n" + "="*60)
        print("DESCRIPTIVE STATISTICS")
        print("="*60)
        
        # Overall summary statistics
        print("\n1. Overall Summary Statistics:")
        print(self.merged_data.describe())
        
        # By country summary
        print("\n2. Summary Statistics by Country:")
        country_stats = self.merged_data.groupby('Country').agg({
            'EBC_millions_usd': ['mean', 'std', 'min', 'max'],
            'ICO_percent': ['mean', 'std', 'min', 'max'],
            'VC_millions_usd': ['mean', 'std', 'min', 'max'],
            'GDP_growth_percent': ['mean', 'std', 'min', 'max'],
            'NRB_count': ['mean', 'std', 'min', 'max'],
            'Employment_growth_percent': ['mean', 'std', 'min', 'max'],
            'Legal_Framework_score': ['mean', 'std', 'min', 'max']
        }).round(3)
        print(country_stats)
        
        # Correlation matrix
        print("\n3. Correlation Matrix (Key Variables):")
        corr_vars = ['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 
                    'GDP_growth_percent', 'NRB_count', 'Employment_growth_percent', 
                    'Legal_Framework_score']
        correlation_matrix = self.merged_data[corr_vars].corr().round(3)
        print(correlation_matrix)
        
        return country_stats, correlation_matrix
    
    def test_hypothesis_1(self):
        """
        Test Hypothesis 1: EBC → GDP Growth Rate
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 1: Equity-Based Crowdfunding → GDP Growth Rate")
        print("="*60)
        
        results = {}
        
        # 1. Individual country regressions
        print("\n1. Individual Country Regressions:")
        countries = self.merged_data['Country'].unique()
        
        for country in countries:
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['EBC_millions_usd', 'GDP_growth_percent'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['EBC_millions_usd'])
                y = country_data['GDP_growth_percent']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'coefficient': model.params[1],
                    'p_value': model.pvalues[1],
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β = {model.params[1]:8.4f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        # 2. Pooled regression with country fixed effects
        print("\n2. Pooled Regression with Country Fixed Effects:")
        pooled_data = self.merged_data.dropna(subset=['EBC_millions_usd', 'GDP_growth_percent'])
        
        # Create country dummies
        country_dummies = pd.get_dummies(pooled_data['Country'], prefix='Country')
        
        # Create the design matrix
        X_pooled = pd.concat([pooled_data[['EBC_millions_usd']], country_dummies], axis=1)
        X_pooled = sm.add_constant(X_pooled)
        y_pooled = pooled_data['GDP_growth_percent']
        
        # Ensure all data is numeric
        X_pooled = X_pooled.astype(float)
        y_pooled = y_pooled.astype(float)
        
        pooled_model = sm.OLS(y_pooled, X_pooled).fit()
        
        print(f"Pooled β = {pooled_model.params[1]:8.4f} | p = {pooled_model.pvalues[1]:6.4f} | R² = {pooled_model.rsquared:6.4f}")
        
        return results, pooled_model
    
    def test_hypothesis_2(self):
        """
        Test Hypothesis 2: ICO → Newly Registered Businesses
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 2: Initial Coin Offerings → Newly Registered Businesses")
        print("="*60)
        
        results = {}
        
        # Handle missing data issues
        print("\n1. Data Availability Analysis:")
        missing_analysis = self.merged_data.groupby('Country').agg({
            'ICO_percent': lambda x: x.notna().sum(),
            'NRB_count': lambda x: x.notna().sum()
        })
        print(missing_analysis)
        
        # 2. Multiple approaches for missing data
        print("\n2. Regression Results (Complete Cases Only):")
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['ICO_percent', 'NRB_count'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['ICO_percent'])
                y = country_data['NRB_count']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'coefficient': model.params[1],
                    'p_value': model.pvalues[1],
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β = {model.params[1]:8.2f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        # 3. Alternative approach using ICO presence indicator
        print("\n3. Alternative Analysis (ICO Presence Indicator):")
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['ICO_present', 'NRB_count'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['ICO_present'])
                y = country_data['NRB_count']
                
                model = sm.OLS(y, X).fit()
                
                # Check if we have enough parameters
                if len(model.params) > 1:
                    print(f"{country:12} | β = {model.params[1]:8.2f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
                else:
                    print(f"{country:12} | Insufficient data for regression | n = {len(country_data)}")
            else:
                print(f"{country:12} | Insufficient data for regression | n = {len(country_data)}")
        
        return results
    
    def test_hypothesis_3(self):
        """
        Test Hypothesis 3: VC → Employment Growth Rate
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 3: Venture Capital → Employment Growth Rate")
        print("="*60)
        
        results = {}
        
        # 1. Individual country regressions
        print("\n1. Individual Country Regressions:")
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['VC_millions_usd', 'Employment_growth_percent'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['VC_millions_usd'])
                y = country_data['Employment_growth_percent']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'coefficient': model.params[1],
                    'p_value': model.pvalues[1],
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β = {model.params[1]:8.6f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        # 2. Pooled regression
        print("\n2. Pooled Regression:")
        pooled_data = self.merged_data.dropna(subset=['VC_millions_usd', 'Employment_growth_percent'])
        
        country_dummies = pd.get_dummies(pooled_data['Country'], prefix='Country')
        
        X_pooled = pd.concat([pooled_data[['VC_millions_usd']], country_dummies], axis=1)
        X_pooled = sm.add_constant(X_pooled)
        y_pooled = pooled_data['Employment_growth_percent']
        
        # Ensure all data is numeric
        X_pooled = X_pooled.astype(float)
        y_pooled = y_pooled.astype(float)
        
        pooled_model = sm.OLS(y_pooled, X_pooled).fit()
        
        print(f"Pooled β = {pooled_model.params[1]:8.6f} | p = {pooled_model.pvalues[1]:6.4f} | R² = {pooled_model.rsquared:6.4f}")
        
        # 3. Non-linear effects test
        print("\n3. Non-linear Effects Test (Quadratic):")
        pooled_data['VC_squared'] = pooled_data['VC_millions_usd'] ** 2
        
        X_nonlinear = pd.concat([pooled_data[['VC_millions_usd', 'VC_squared']], country_dummies], axis=1)
        X_nonlinear = sm.add_constant(X_nonlinear)
        
        # Ensure all data is numeric
        X_nonlinear = X_nonlinear.astype(float)
        
        nonlinear_model = sm.OLS(y_pooled, X_nonlinear).fit()
        
        print(f"Linear β = {nonlinear_model.params[1]:8.6f} | Quadratic β = {nonlinear_model.params[2]:8.6f}")
        print(f"Quadratic p-value = {nonlinear_model.pvalues[2]:6.4f}")
        
        return results, pooled_model, nonlinear_model
    
    def test_hypothesis_4(self):
        """
        Test Hypothesis 4: Legal Framework Moderation
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 4: Legal Framework Moderation")
        print("="*60)
        
        # Remove Nigeria due to zero legal framework scores
        analysis_data = self.merged_data[self.merged_data['Country'] != 'Nigeria'].dropna(subset=[
            'EBC_std', 'ICO_std', 'VC_std', 'LF_std', 'Entrepreneurial_Development_Index'
        ])
        
        print(f"Analysis sample: {len(analysis_data)} observations (excluding Nigeria)")
        
        # 1. Main effects model
        print("\n1. Main Effects Model:")
        X_main = sm.add_constant(analysis_data[['EBC_std', 'ICO_std', 'VC_std', 'LF_std']])
        y = analysis_data['Entrepreneurial_Development_Index']
        
        main_model = sm.OLS(y, X_main).fit()
        
        print("Main Effects Results:")
        for var, coef, pval in zip(['EBC', 'ICO', 'VC', 'LF'], 
                                  main_model.params[1:], main_model.pvalues[1:]):
            print(f"{var:8} | β = {coef:8.4f} | p = {pval:6.4f}")
        print(f"R² = {main_model.rsquared:6.4f}")
        
        # 2. Full model with interactions
        print("\n2. Full Model with Interaction Terms:")
        X_full = sm.add_constant(analysis_data[['EBC_std', 'ICO_std', 'VC_std', 'LF_std', 
                                               'EBC_LF_interaction', 'ICO_LF_interaction', 'VC_LF_interaction']])
        
        full_model = sm.OLS(y, X_full).fit()
        
        print("Full Model Results:")
        for var, coef, pval in zip(['EBC', 'ICO', 'VC', 'LF', 'EBC×LF', 'ICO×LF', 'VC×LF'], 
                                  full_model.params[1:], full_model.pvalues[1:]):
            print(f"{var:8} | β = {coef:8.4f} | p = {pval:6.4f}")
        print(f"R² = {full_model.rsquared:6.4f}")
        
        # 3. Model comparison
        print("\n3. Model Comparison:")
        print(f"Main Effects R² = {main_model.rsquared:6.4f}")
        print(f"Full Model R² = {full_model.rsquared:6.4f}")
        print(f"R² Improvement = {full_model.rsquared - main_model.rsquared:6.4f}")
        
        # F-test for joint significance of interaction terms
        f_test = full_model.f_test('EBC_LF_interaction = ICO_LF_interaction = VC_LF_interaction = 0')
        print(f"F-test for interaction terms: F = {f_test.fvalue:6.4f}, p = {f_test.pvalue:6.4f}")
        
        return main_model, full_model, f_test
    
    def generate_visualizations(self):
        """
        Generate key visualizations for the analysis
        """
        print("\n" + "="*60)
        print("GENERATING VISUALIZATIONS")
        print("="*60)
        
        # Create figure with subplots
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Hypothesis Testing Results: Innovative Funding and Entrepreneurial Development', 
                    fontsize=16, fontweight='bold')
        
        # 1. Hypothesis 1: EBC vs GDP Growth
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['EBC_millions_usd', 'GDP_growth_percent'])
            axes[0, 0].scatter(country_data['EBC_millions_usd'], country_data['GDP_growth_percent'], 
                              label=country, alpha=0.7, s=60)
        
        axes[0, 0].set_xlabel('EBC (Millions USD)')
        axes[0, 0].set_ylabel('GDP Growth Rate (%)')
        axes[0, 0].set_title('H1: EBC → GDP Growth')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Hypothesis 2: ICO vs NRB
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['ICO_percent', 'NRB_count'])
            axes[0, 1].scatter(country_data['ICO_percent'], country_data['NRB_count'], 
                              label=country, alpha=0.7, s=60)
        
        axes[0, 1].set_xlabel('ICO (%)')
        axes[0, 1].set_ylabel('Newly Registered Businesses')
        axes[0, 1].set_title('H2: ICO → Newly Registered Businesses')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Hypothesis 3: VC vs Employment Growth
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['VC_millions_usd', 'Employment_growth_percent'])
            axes[0, 2].scatter(country_data['VC_millions_usd'], country_data['Employment_growth_percent'], 
                              label=country, alpha=0.7, s=60)
        
        axes[0, 2].set_xlabel('Venture Capital (Millions USD)')
        axes[0, 2].set_ylabel('Employment Growth Rate (%)')
        axes[0, 2].set_title('H3: VC → Employment Growth')
        axes[0, 2].legend()
        axes[0, 2].grid(True, alpha=0.3)
        
        # 4. Legal Framework Distribution
        lf_data = self.merged_data[self.merged_data['Legal_Framework_score'] > 0]  # Exclude Nigeria
        axes[1, 0].boxplot([lf_data[lf_data['Country'] == country]['Legal_Framework_score'] 
                           for country in lf_data['Country'].unique()],
                          labels=lf_data['Country'].unique())
        axes[1, 0].set_ylabel('Legal Framework Score')
        axes[1, 0].set_title('Legal Framework Distribution by Country')
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # 5. Time Series Trends
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['Year', 'Innovative_Funding_Index'])
            axes[1, 1].plot(country_data['Year'], country_data['Innovative_Funding_Index'], 
                           marker='o', label=country, linewidth=2)
        
        axes[1, 1].set_xlabel('Year')
        axes[1, 1].set_ylabel('Innovative Funding Index')
        axes[1, 1].set_title('Innovative Funding Trends Over Time')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        # 6. Correlation Heatmap
        corr_vars = ['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 
                    'GDP_growth_percent', 'NRB_count', 'Employment_growth_percent', 
                    'Legal_Framework_score']
        correlation_matrix = self.merged_data[corr_vars].corr()
        
        im = axes[1, 2].imshow(correlation_matrix, cmap='RdBu_r', aspect='auto', vmin=-1, vmax=1)
        axes[1, 2].set_xticks(range(len(corr_vars)))
        axes[1, 2].set_yticks(range(len(corr_vars)))
        axes[1, 2].set_xticklabels([var.replace('_', '\n') for var in corr_vars], rotation=45, ha='right')
        axes[1, 2].set_yticklabels([var.replace('_', '\n') for var in corr_vars])
        axes[1, 2].set_title('Correlation Matrix')
        
        # Add correlation values
        for i in range(len(corr_vars)):
            for j in range(len(corr_vars)):
                text = axes[1, 2].text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}',
                                     ha="center", va="center", color="black", fontsize=8)
        
        plt.tight_layout()
        plt.savefig('hypothesis_testing_results.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Visualizations saved as 'hypothesis_testing_results.png'")
    
    def run_complete_analysis(self):
        """
        Run the complete hypothesis testing analysis
        """
        # Load and clean data
        self.load_and_clean_data()
        
        # Generate descriptive statistics
        self.generate_descriptive_statistics()
        
        # Test all hypotheses
        h1_results, h1_pooled = self.test_hypothesis_1()
        h2_results = self.test_hypothesis_2()
        h3_results, h3_pooled, h3_nonlinear = self.test_hypothesis_3()
        h4_main, h4_full, h4_f_test = self.test_hypothesis_4()
        
        # Generate visualizations
        self.generate_visualizations()
        
        # Store results
        self.results = {
            'h1': {'individual': h1_results, 'pooled': h1_pooled},
            'h2': h2_results,
            'h3': {'individual': h3_results, 'pooled': h3_pooled, 'nonlinear': h3_nonlinear},
            'h4': {'main': h4_main, 'full': h4_full, 'f_test': h4_f_test}
        }
        
        print("\n" + "="*60)
        print("ANALYSIS COMPLETED SUCCESSFULLY")
        print("="*60)
        
        return self.results

def main():
    """
    Main execution function
    """
    try:
        # Initialize the framework
        framework = HypothesisTestingFramework()
        
        # Run complete analysis
        results = framework.run_complete_analysis()
        
        # Summary of key findings
        print("\n" + "="*60)
        print("KEY FINDINGS SUMMARY")
        print("="*60)
        
        # Hypothesis 1 summary
        h1_pooled = results['h1']['pooled']
        print(f"\nHypothesis 1 (EBC → GDP):")
        print(f"  Pooled β = {h1_pooled.params[1]:.4f} (p = {h1_pooled.pvalues[1]:.4f})")
        print(f"  R² = {h1_pooled.rsquared:.4f}")
        
        # Hypothesis 2 summary
        print(f"\nHypothesis 2 (ICO → NRB):")
        print(f"  Note: Limited by missing data - see individual country results above")
        
        # Hypothesis 3 summary
        h3_pooled = results['h3']['pooled']
        print(f"\nHypothesis 3 (VC → Employment):")
        print(f"  Pooled β = {h3_pooled.params[1]:.6f} (p = {h3_pooled.pvalues[1]:.4f})")
        print(f"  R² = {h3_pooled.rsquared:.4f}")
        
        # Hypothesis 4 summary
        h4_full = results['h4']['full']
        h4_f_test = results['h4']['f_test']
        print(f"\nHypothesis 4 (Legal Framework Moderation):")
        print(f"  Full Model R² = {h4_full.rsquared:.4f}")
        print(f"  Interaction Terms F-test: F = {h4_f_test.fvalue:.4f} (p = {h4_f_test.pvalue:.4f})")
        
        print("\n" + "="*60)
        print("ANALYSIS COMPLETE")
        print("="*60)
        
    except Exception as e:
        print(f"Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
