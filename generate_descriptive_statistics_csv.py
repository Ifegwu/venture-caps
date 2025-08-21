#!/usr/bin/env python3
"""
Generate Descriptive Statistics and Export to CSV
Extract descriptive statistics from the hypothesis testing framework and save to CSV files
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

class DescriptiveStatisticsExporter:
    """
    Generate and export descriptive statistics to CSV format
    """
    
    def __init__(self):
        self.data = {}
        self.merged_data = None
        
    def load_and_clean_data(self):
        """
        Load and clean all hypothesis datasets
        """
        print("Loading and preparing datasets...")
        
        # Load datasets
        h1_data = pd.read_csv('Hypothesis 1-Crowdfunding vs GDP.csv')
        self.data['h1'] = self.clean_hypothesis_1_data(h1_data)
        
        h2_data = pd.read_csv('Hypothesis 2-Initial Coin Offering vs Newly Registered Business.csv')
        self.data['h2'] = self.clean_hypothesis_2_data(h2_data)
        
        h3_data = pd.read_csv('Hypothesis 3-Venture Capitals Vs Emplyment Growth Rate.csv')
        self.data['h3'] = self.clean_hypothesis_3_data(h3_data)
        
        h4_data = pd.read_csv('Hypothesis 4-Government Support Policies to Entrepreneurship.csv')
        self.data['h4'] = self.clean_hypothesis_4_data(h4_data)
        
        # Create merged dataset
        self.create_merged_dataset()
        print(f"Data loaded successfully with {len(self.merged_data)} observations")
        
    def clean_hypothesis_1_data(self, df):
        """Clean Hypothesis 1 data (EBC vs GDP)"""
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'EBC_thousands_usd', 'GDP_growth_percent']
        df_clean['EBC_millions_usd'] = df_clean['EBC_thousands_usd'] / 1000
        df_clean['EBC_thousands_usd'] = pd.to_numeric(df_clean['EBC_thousands_usd'], errors='coerce')
        df_clean['GDP_growth_percent'] = pd.to_numeric(df_clean['GDP_growth_percent'], errors='coerce')
        df_clean['EBC_millions_usd'] = pd.to_numeric(df_clean['EBC_millions_usd'], errors='coerce')
        return df_clean
    
    def clean_hypothesis_2_data(self, df):
        """Clean Hypothesis 2 data (ICO vs NRB)"""
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'ICO_percent', 'NRB_count']
        df_clean['ICO_percent'] = df_clean['ICO_percent'].replace('N/A', np.nan)
        df_clean['ICO_percent'] = pd.to_numeric(df_clean['ICO_percent'], errors='coerce')
        df_clean['NRB_count'] = df_clean['NRB_count'].astype(str).str.replace(',', '')
        df_clean['NRB_count'] = df_clean['NRB_count'].replace('N/A', np.nan)
        df_clean['NRB_count'] = pd.to_numeric(df_clean['NRB_count'], errors='coerce')
        df_clean['ICO_present'] = df_clean['ICO_percent'].notna().astype(int)
        return df_clean
    
    def clean_hypothesis_3_data(self, df):
        """Clean Hypothesis 3 data (VC vs Employment Growth)"""
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'VC_millions_usd', 'Employment_growth_percent']
        df_clean['VC_millions_usd'] = pd.to_numeric(df_clean['VC_millions_usd'], errors='coerce')
        df_clean['Employment_growth_percent'] = pd.to_numeric(df_clean['Employment_growth_percent'], errors='coerce')
        return df_clean
    
    def clean_hypothesis_4_data(self, df):
        """Clean Hypothesis 4 data (Legal Framework)"""
        df_clean = df.copy()
        df_clean.columns = ['Country', 'Year', 'Legal_Framework_score']
        df_clean['Legal_Framework_score'] = pd.to_numeric(df_clean['Legal_Framework_score'], errors='coerce')
        return df_clean
    
    def create_merged_dataset(self):
        """Merge all datasets and create composite variables"""
        merged = self.data['h1'].copy()
        merged = merged.merge(self.data['h2'], on=['Year', 'Country'], how='outer')
        merged = merged.merge(self.data['h3'], on=['Year', 'Country'], how='outer')
        merged = merged.merge(self.data['h4'], on=['Year', 'Country'], how='outer')
        
        numeric_columns = [
            'EBC_thousands_usd', 'EBC_millions_usd', 'GDP_growth_percent',
            'ICO_percent', 'NRB_count', 'ICO_present',
            'VC_millions_usd', 'Employment_growth_percent',
            'Legal_Framework_score'
        ]
        
        for col in numeric_columns:
            if col in merged.columns:
                merged[col] = pd.to_numeric(merged[col], errors='coerce')
        
        merged['Innovative_Funding_Index'] = (
            merged['EBC_millions_usd'].fillna(0) * 0.4 +
            merged['ICO_percent'].fillna(0) * 0.3 +
            merged['VC_millions_usd'].fillna(0) * 0.3
        )
        
        merged['Entrepreneurial_Development_Index'] = (
            merged['GDP_growth_percent'].fillna(0) * 0.4 +
            merged['NRB_count'].fillna(0) / 1000000 * 0.3 +
            merged['Employment_growth_percent'].fillna(0) * 0.3
        )
        
        scaler = StandardScaler()
        merged[['EBC_std', 'ICO_std', 'VC_std', 'LF_std']] = scaler.fit_transform(
            merged[['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 'Legal_Framework_score']].fillna(0)
        )
        
        merged['EBC_LF_interaction'] = merged['EBC_std'] * merged['LF_std']
        merged['ICO_LF_interaction'] = merged['ICO_std'] * merged['LF_std']
        merged['VC_LF_interaction'] = merged['VC_std'] * merged['LF_std']
        
        self.merged_data = merged

    def generate_overall_summary_statistics(self):
        """Generate overall summary statistics and export to CSV"""
        print("\nGenerating overall summary statistics...")
        
        # Overall summary statistics
        overall_stats = self.merged_data.describe()
        
        # Save to CSV
        overall_stats.to_csv('descriptive_statistics_overall.csv')
        print("Saved: descriptive_statistics_overall.csv")
        
        return overall_stats

    def generate_country_summary_statistics(self):
        """Generate country-specific summary statistics and export to CSV"""
        print("\nGenerating country summary statistics...")
        
        # By country summary
        country_stats = self.merged_data.groupby('Country').agg({
            'EBC_millions_usd': ['mean', 'std', 'min', 'max'],
            'ICO_percent': ['mean', 'std', 'min', 'max'],
            'VC_millions_usd': ['mean', 'std', 'min', 'max'],
            'GDP_growth_percent': ['mean', 'std', 'min', 'max'],
            'NRB_count': ['mean', 'std', 'min', 'max'],
            'Employment_growth_percent': ['mean', 'std', 'min', 'max'],
            'Legal_Framework_score': ['mean', 'std', 'min', 'max']
        }).round(3)
        
        # Flatten column names for better CSV export
        country_stats.columns = ['_'.join(col).strip() for col in country_stats.columns.values]
        country_stats.reset_index(inplace=True)
        
        # Save to CSV
        country_stats.to_csv('descriptive_statistics_by_country.csv', index=False)
        print("Saved: descriptive_statistics_by_country.csv")
        
        return country_stats

    def generate_correlation_matrix(self):
        """Generate correlation matrix and export to CSV"""
        print("\nGenerating correlation matrix...")
        
        # Correlation matrix
        corr_vars = ['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 
                    'GDP_growth_percent', 'NRB_count', 'Employment_growth_percent', 
                    'Legal_Framework_score']
        correlation_matrix = self.merged_data[corr_vars].corr().round(3)
        
        # Save to CSV
        correlation_matrix.to_csv('correlation_matrix.csv')
        print("Saved: correlation_matrix.csv")
        
        return correlation_matrix

    def generate_variable_summary(self):
        """Generate detailed variable summary and export to CSV"""
        print("\nGenerating variable summary...")
        
        # Select key variables for detailed analysis
        key_vars = ['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 
                   'GDP_growth_percent', 'NRB_count', 'Employment_growth_percent', 
                   'Legal_Framework_score']
        
        variable_summary = []
        
        for var in key_vars:
            var_data = self.merged_data[var].dropna()
            
            summary = {
                'Variable': var,
                'Count': len(var_data),
                'Mean': var_data.mean(),
                'Std': var_data.std(),
                'Min': var_data.min(),
                'Q25': var_data.quantile(0.25),
                'Median': var_data.median(),
                'Q75': var_data.quantile(0.75),
                'Max': var_data.max(),
                'Missing_Values': self.merged_data[var].isna().sum(),
                'Missing_Percentage': (self.merged_data[var].isna().sum() / len(self.merged_data)) * 100
            }
            variable_summary.append(summary)
        
        variable_summary_df = pd.DataFrame(variable_summary)
        variable_summary_df = variable_summary_df.round(3)
        
        # Save to CSV
        variable_summary_df.to_csv('variable_summary_statistics.csv', index=False)
        print("Saved: variable_summary_statistics.csv")
        
        return variable_summary_df

    def generate_time_series_summary(self):
        """Generate time series summary by year and export to CSV"""
        print("\nGenerating time series summary...")
        
        # Summary by year
        yearly_stats = self.merged_data.groupby('Year').agg({
            'EBC_millions_usd': ['mean', 'std'],
            'ICO_percent': ['mean', 'std'],
            'VC_millions_usd': ['mean', 'std'],
            'GDP_growth_percent': ['mean', 'std'],
            'NRB_count': ['mean', 'std'],
            'Employment_growth_percent': ['mean', 'std'],
            'Legal_Framework_score': ['mean', 'std']
        }).round(3)
        
        # Flatten column names
        yearly_stats.columns = ['_'.join(col).strip() for col in yearly_stats.columns.values]
        yearly_stats.reset_index(inplace=True)
        
        # Save to CSV
        yearly_stats.to_csv('time_series_summary_by_year.csv', index=False)
        print("Saved: time_series_summary_by_year.csv")
        
        return yearly_stats

    def generate_all_descriptive_statistics(self):
        """Generate all descriptive statistics and export to CSV files"""
        print("="*60)
        print("GENERATING DESCRIPTIVE STATISTICS AND EXPORTING TO CSV")
        print("="*60)
        
        # Load data
        self.load_and_clean_data()
        
        # Generate all statistics
        overall_stats = self.generate_overall_summary_statistics()
        country_stats = self.generate_country_summary_statistics()
        correlation_matrix = self.generate_correlation_matrix()
        variable_summary = self.generate_variable_summary()
        yearly_stats = self.generate_time_series_summary()
        
        # Create a comprehensive summary
        print("\n" + "="*60)
        print("DESCRIPTIVE STATISTICS SUMMARY")
        print("="*60)
        
        print(f"\nDataset Overview:")
        print(f"- Total Observations: {len(self.merged_data)}")
        print(f"- Countries: {len(self.merged_data['Country'].unique())}")
        print(f"- Years: {len(self.merged_data['Year'].unique())}")
        print(f"- Variables: {len(self.merged_data.columns)}")
        
        print(f"\nGenerated CSV Files:")
        print("1. descriptive_statistics_overall.csv - Overall summary statistics")
        print("2. descriptive_statistics_by_country.csv - Country-specific statistics")
        print("3. correlation_matrix.csv - Variable correlation matrix")
        print("4. variable_summary_statistics.csv - Detailed variable analysis")
        print("5. time_series_summary_by_year.csv - Yearly trends")
        
        # Display sample of overall statistics
        print(f"\nSample Overall Statistics:")
        print(overall_stats.head())
        
        return {
            'overall_stats': overall_stats,
            'country_stats': country_stats,
            'correlation_matrix': correlation_matrix,
            'variable_summary': variable_summary,
            'yearly_stats': yearly_stats
        }

def main():
    """Main execution function"""
    try:
        exporter = DescriptiveStatisticsExporter()
        results = exporter.generate_all_descriptive_statistics()
        print("\nAll descriptive statistics have been exported to CSV files!")
        
    except Exception as e:
        print(f"Error during descriptive statistics generation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
