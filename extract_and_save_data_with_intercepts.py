#!/usr/bin/env python3
"""
Script to extract and save the merged data from the hypothesis testing framework
INCLUDING INTERCEPT VALUES (β₀)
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

    def test_hypothesis_1(self):
        """
        Test Hypothesis 1: EBC → GDP Growth Rate
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 1: Equity-Based Crowdfunding → GDP Growth Rate")
        print("="*60)
        
        results = {}
        
        # Individual country regressions
        print("\n1. Individual Country Regressions:")
        countries = self.merged_data['Country'].unique()
        
        for country in countries:
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['EBC_millions_usd', 'GDP_growth_percent'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['EBC_millions_usd'])
                y = country_data['GDP_growth_percent']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'intercept': model.params[0],  # β₀ (intercept)
                    'coefficient': model.params[1],  # β₁ (slope)
                    'intercept_p_value': model.pvalues[0],  # p-value for intercept
                    'p_value': model.pvalues[1],  # p-value for coefficient
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β₀ = {model.params[0]:8.4f} | β₁ = {model.params[1]:8.4f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        return results

    def test_hypothesis_2(self):
        """
        Test Hypothesis 2: ICO → Newly Registered Businesses
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 2: Initial Coin Offerings → Newly Registered Businesses")
        print("="*60)
        
        results = {}
        
        # Regression results for each country
        print("\n1. Regression Results (Complete Cases Only):")
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['ICO_percent', 'NRB_count'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['ICO_percent'])
                y = country_data['NRB_count']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'intercept': model.params[0],  # β₀ (intercept)
                    'coefficient': model.params[1],  # β₁ (slope)
                    'intercept_p_value': model.pvalues[0],  # p-value for intercept
                    'p_value': model.pvalues[1],  # p-value for coefficient
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β₀ = {model.params[0]:8.2f} | β₁ = {model.params[1]:8.2f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        return results

    def test_hypothesis_3(self):
        """
        Test Hypothesis 3: VC → Employment Growth Rate
        """
        print("\n" + "="*60)
        print("HYPOTHESIS 3: Venture Capital → Employment Growth Rate")
        print("="*60)
        
        results = {}
        
        # Individual country regressions
        print("\n1. Individual Country Regressions:")
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['VC_millions_usd', 'Employment_growth_percent'])
            
            if len(country_data) > 2:
                X = sm.add_constant(country_data['VC_millions_usd'])
                y = country_data['Employment_growth_percent']
                
                model = sm.OLS(y, X).fit()
                
                results[country] = {
                    'intercept': model.params[0],  # β₀ (intercept)
                    'coefficient': model.params[1],  # β₁ (slope)
                    'intercept_p_value': model.pvalues[0],  # p-value for intercept
                    'p_value': model.pvalues[1],  # p-value for coefficient
                    'r_squared': model.rsquared,
                    'n_obs': len(country_data)
                }
                
                print(f"{country:12} | β₀ = {model.params[0]:8.6f} | β₁ = {model.params[1]:8.6f} | p = {model.pvalues[1]:6.4f} | R² = {model.rsquared:6.4f} | n = {len(country_data)}")
        
        return results

    def generate_hypothesis_summary_csv(self):
        """
        Generate summary CSV with all hypothesis testing results INCLUDING INTERCEPTS
        """
        print("\n" + "="*60)
        print("GENERATING HYPOTHESIS TESTING SUMMARY CSV (WITH INTERCEPTS)")
        print("="*60)
        
        # Test all hypotheses
        h1_results = self.test_hypothesis_1()
        h2_results = self.test_hypothesis_2()
        h3_results = self.test_hypothesis_3()
        
        # Create summary dataframe
        summary_data = []
        
        # Hypothesis 1 results
        for country, result in h1_results.items():
            summary_data.append({
                'Hypothesis': 'H1: EBC→GDP',
                'Country': country,
                'Intercept_β₀': result['intercept'],
                'Coefficient_β₁': result['coefficient'],
                'Intercept_P_Value': result['intercept_p_value'],
                'Coefficient_P_Value': result['p_value'],
                'R_Squared': result['r_squared'],
                'Significant': 'Yes' if result['p_value'] < 0.05 else 'No',
                'Effect_Direction': 'Positive' if result['coefficient'] > 0 else 'Negative',
                'N_Observations': result['n_obs']
            })
        
        # Hypothesis 2 results
        for country, result in h2_results.items():
            summary_data.append({
                'Hypothesis': 'H2: ICO→NRB',
                'Country': country,
                'Intercept_β₀': result['intercept'],
                'Coefficient_β₁': result['coefficient'],
                'Intercept_P_Value': result['intercept_p_value'],
                'Coefficient_P_Value': result['p_value'],
                'R_Squared': result['r_squared'],
                'Significant': 'Yes' if result['p_value'] < 0.05 else 'No',
                'Effect_Direction': 'Positive' if result['coefficient'] > 0 else 'Negative',
                'N_Observations': result['n_obs']
            })
        
        # Hypothesis 3 results
        for country, result in h3_results.items():
            summary_data.append({
                'Hypothesis': 'H3: VC→Employment',
                'Country': country,
                'Intercept_β₀': result['intercept'],
                'Coefficient_β₁': result['coefficient'],
                'Intercept_P_Value': result['intercept_p_value'],
                'Coefficient_P_Value': result['p_value'],
                'R_Squared': result['r_squared'],
                'Significant': 'Yes' if result['p_value'] < 0.05 else 'No',
                'Effect_Direction': 'Positive' if result['coefficient'] > 0 else 'Negative',
                'N_Observations': result['n_obs']
            })
        
        # Create DataFrame and save to CSV
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_csv('hypothesis_testing_summary_with_intercepts.csv', index=False)
        
        print(f"\nHypothesis testing summary with intercepts saved to 'hypothesis_testing_summary_with_intercepts.csv'")
        print(f"Total results: {len(summary_df)} country-hypothesis combinations")
        
        # Display the first few rows to show the new format
        print("\nFirst few rows of the new summary:")
        print(summary_df.head())
        
        return summary_df

def main():
    # Initialize the framework
    framework = HypothesisTestingFramework()
    
    # Load and clean data
    framework.load_and_clean_data()
    
    # Print merged data
    print("\n" + "="*60)
    print("MERGED DATASET")
    print("="*60)
    print(framework.merged_data)
    
    # Save to CSV file
    framework.merged_data.to_csv('framework-merge.csv', index=False)
    print(f"\nData saved to 'framework-merge.csv' with {len(framework.merged_data)} rows and {len(framework.merged_data.columns)} columns")
    
    # Generate hypothesis testing summary with intercepts
    summary_df = framework.generate_hypothesis_summary_csv()
    
    # Display basic info about the saved files
    print(f"\nDataset shape: {framework.merged_data.shape}")
    print(f"Columns: {list(framework.merged_data.columns)}")
    print(f"\nHypothesis summary shape: {summary_df.shape}")
    print(f"Summary columns: {list(summary_df.columns)}")
    
    # Explain the regression equation format
    print("\n" + "="*60)
    print("REGRESSION EQUATION FORMAT")
    print("="*60)
    print("For each hypothesis, the regression equation is:")
    print("Y = β₀ + β₁X + ε")
    print("Where:")
    print("- Y is the dependent variable (GDP growth, NRB count, or Employment growth)")
    print("- X is the independent variable (EBC, ICO, or VC)")
    print("- β₀ is the intercept (constant term)")
    print("- β₁ is the coefficient (slope)")
    print("- ε is the error term")
    print("\nThe intercept β₀ represents the expected value of Y when X = 0")

if __name__ == "__main__":
    main()
