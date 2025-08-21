#!/usr/bin/env python3
"""
Generate Individual Visualization Plots
Extract and save each visualization from the hypothesis testing results as separate PNG files
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class IndividualPlotGenerator:
    """
    Generate individual plots for hypothesis testing visualizations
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

    def plot_h1_ebc_gdp(self):
        """Plot H1: EBC → GDP Growth"""
        plt.figure(figsize=(12, 8))
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['EBC_millions_usd', 'GDP_growth_percent'])
            plt.scatter(country_data['EBC_millions_usd'], country_data['GDP_growth_percent'], 
                       label=country, alpha=0.7, s=80)
        
        plt.xlabel('EBC (Millions USD)', fontsize=12)
        plt.ylabel('GDP Growth Rate (%)', fontsize=12)
        plt.title('H1: EBC → GDP Growth', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('H1_EBC_GDP_Growth.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: H1_EBC_GDP_Growth.png")

    def plot_h2_ico_nrb(self):
        """Plot H2: ICO → Newly Registered Businesses"""
        plt.figure(figsize=(12, 8))
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['ICO_percent', 'NRB_count'])
            plt.scatter(country_data['ICO_percent'], country_data['NRB_count'], 
                       label=country, alpha=0.7, s=80)
        
        plt.xlabel('ICO (%)', fontsize=12)
        plt.ylabel('Newly Registered Businesses', fontsize=12)
        plt.title('H2: ICO → Newly Registered Businesses', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('H2_ICO_Newly_Registered_Businesses.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: H2_ICO_Newly_Registered_Businesses.png")

    def plot_h3_vc_employment(self):
        """Plot H3: VC → Employment Growth"""
        plt.figure(figsize=(12, 8))
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['VC_millions_usd', 'Employment_growth_percent'])
            plt.scatter(country_data['VC_millions_usd'], country_data['Employment_growth_percent'], 
                       label=country, alpha=0.7, s=80)
        
        plt.xlabel('Venture Capital (Millions USD)', fontsize=12)
        plt.ylabel('Employment Growth Rate (%)', fontsize=12)
        plt.title('H3: VC → Employment Growth', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('H3_VC_Employment_Growth.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: H3_VC_Employment_Growth.png")

    def plot_legal_framework_distribution(self):
        """Plot Legal Framework Distribution by Country"""
        plt.figure(figsize=(12, 8))
        
        lf_data = self.merged_data[self.merged_data['Legal_Framework_score'] > 0]
        countries = lf_data['Country'].unique()
        
        box_data = [lf_data[lf_data['Country'] == country]['Legal_Framework_score'] 
                   for country in countries]
        
        plt.boxplot(box_data, labels=countries)
        plt.ylabel('Legal Framework Score', fontsize=12)
        plt.title('Legal Framework Distribution by Country', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('Legal_Framework_Distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: Legal_Framework_Distribution.png")

    def plot_innovative_funding_trends(self):
        """Plot Innovative Funding Trends Over Time"""
        plt.figure(figsize=(12, 8))
        
        for country in self.merged_data['Country'].unique():
            country_data = self.merged_data[self.merged_data['Country'] == country].dropna(subset=['Year', 'Innovative_Funding_Index'])
            plt.plot(country_data['Year'], country_data['Innovative_Funding_Index'], 
                    marker='o', label=country, linewidth=2, markersize=6)
        
        plt.xlabel('Year', fontsize=12)
        plt.ylabel('Innovative Funding Index', fontsize=12)
        plt.title('Innovative Funding Trends Over Time', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('Innovative_Funding_Trends.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: Innovative_Funding_Trends.png")

    def plot_correlation_matrix(self):
        """Plot Correlation Matrix Heatmap"""
        plt.figure(figsize=(12, 10))
        
        corr_vars = ['EBC_millions_usd', 'ICO_percent', 'VC_millions_usd', 
                    'GDP_growth_percent', 'NRB_count', 'Employment_growth_percent', 
                    'Legal_Framework_score']
        
        correlation_matrix = self.merged_data[corr_vars].corr()
        
        # Create heatmap
        mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
        sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='RdBu_r', 
                   center=0, square=True, linewidths=0.5, cbar_kws={"shrink": .8},
                   fmt='.2f', annot_kws={'size': 10})
        
        plt.title('Correlation Matrix', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig('Correlation_Matrix.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved: Correlation_Matrix.png")

    def generate_all_plots(self):
        """Generate all individual plots"""
        print("="*60)
        print("GENERATING INDIVIDUAL VISUALIZATION PLOTS")
        print("="*60)
        
        # Load data
        self.load_and_clean_data()
        
        # Generate each plot
        print("\nGenerating individual plots...")
        
        # Hypothesis plots
        self.plot_h1_ebc_gdp()
        self.plot_h2_ico_nrb()
        self.plot_h3_vc_employment()
        
        # Supporting visualizations
        self.plot_legal_framework_distribution()
        self.plot_innovative_funding_trends()
        self.plot_correlation_matrix()
        
        print("\n" + "="*60)
        print("ALL PLOTS GENERATED SUCCESSFULLY")
        print("="*60)
        print("\nGenerated files:")
        print("1. H1_EBC_GDP_Growth.png")
        print("2. H2_ICO_Newly_Registered_Businesses.png")
        print("3. H3_VC_Employment_Growth.png")
        print("4. Legal_Framework_Distribution.png")
        print("5. Innovative_Funding_Trends.png")
        print("6. Correlation_Matrix.png")

def main():
    """Main execution function"""
    try:
        generator = IndividualPlotGenerator()
        generator.generate_all_plots()
        print("\nAll individual plots have been saved as high-resolution PNG files!")
        
    except Exception as e:
        print(f"Error during plot generation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
