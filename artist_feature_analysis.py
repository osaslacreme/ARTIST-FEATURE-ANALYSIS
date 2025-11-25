#!/usr/bin/env python3
"""
Artist Feature Distribution Analysis

This script analyzes and visualizes the distribution of features in the enriched artist dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

def main():
    # Set style for better visualizations
    plt.style.use('seaborn-v0_8')
    sns.set_palette("husl")
    
    # Display settings
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    
    print("=" * 80)
    print("ARTIST FEATURE DISTRIBUTION ANALYSIS")
    print("=" * 80)
    
    # Load the dataset
    print("\n1. Loading dataset...")
    df = pd.read_csv('enriched_artist_summary_20251030_154818.csv')
    
    # Basic dataset information
    print(f"Dataset Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Handle missing values
    print(f"\n2. Handling missing values...")
    print(f"Missing values in avg_track_age before: {df['avg_track_age'].isnull().sum()}")
    df['avg_track_age'].fillna(df['avg_track_age'].median(), inplace=True)
    print(f"Missing values in avg_track_age after: {df['avg_track_age'].isnull().sum()}")
    
    # Define numerical columns
    numerical_cols = ['track_count', 'avg_popularity', 'max_popularity', 'hit_count', 
                      'recent_tracks', 'classic_tracks', 'avg_track_age', 'hit_ratio']
    
    # Basic statistics
    print("\n3. Descriptive Statistics:")
    print(df[numerical_cols].describe().round(2))
    
    # Create visualizations
    print("\n4. Generating visualizations...")
    
    # 1. Categorical Features Distribution
    create_categorical_plots(df)
    
    # 2. Numerical Features Distribution
    create_numerical_plots(df, numerical_cols)
    
    # 3. Box Plots for Outlier Detection
    create_box_plots(df, numerical_cols)
    
    # 4. Correlation Analysis
    create_correlation_analysis(df, numerical_cols)
    
    # 5. Regional Analysis
    create_regional_analysis(df, numerical_cols)
    
    # 6. Top Performers Analysis
    create_top_performers_analysis(df)
    
    # 7. Summary Statistics
    generate_summary(df, numerical_cols)
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE - Check the generated plots!")
    print("=" * 80)

def create_categorical_plots(df):
    """Create plots for categorical features"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Distribution of Categorical Features', fontsize=16, fontweight='bold')
    
    # Country distribution
    country_counts = df['country'].value_counts().head(10)
    axes[0, 0].barh(range(len(country_counts)), country_counts.values)
    axes[0, 0].set_yticks(range(len(country_counts)))
    axes[0, 0].set_yticklabels(country_counts.index)
    axes[0, 0].set_xlabel('Number of Artists')
    axes[0, 0].set_title('Top 10 Countries')
    axes[0, 0].grid(axis='x', alpha=0.3)
    
    # Region distribution
    region_counts = df['region'].value_counts()
    axes[0, 1].pie(region_counts.values, labels=region_counts.index, autopct='%1.1f%%')
    axes[0, 1].set_title('Regional Distribution')
    
    # Hit count distribution (as categorical)
    hit_categories = pd.cut(df['hit_count'], bins=[-1, 0, 1, 5, 10, 100], 
                           labels=['No Hits', '1 Hit', '2-5 Hits', '6-10 Hits', '10+ Hits'])
    hit_cat_counts = hit_categories.value_counts().sort_index()
    axes[1, 0].bar(range(len(hit_cat_counts)), hit_cat_counts.values)
    axes[1, 0].set_xticks(range(len(hit_cat_counts)))
    axes[1, 0].set_xticklabels(hit_cat_counts.index, rotation=45)
    axes[1, 0].set_ylabel('Number of Artists')
    axes[1, 0].set_title('Hit Count Categories')
    axes[1, 0].grid(axis='y', alpha=0.3)
    
    # Track count categories
    track_categories = pd.cut(df['track_count'], bins=[0, 10, 25, 50, 100, 500], 
                             labels=['1-10', '11-25', '26-50', '51-100', '100+'])
    track_cat_counts = track_categories.value_counts().sort_index()
    axes[1, 1].bar(range(len(track_cat_counts)), track_cat_counts.values, color='orange')
    axes[1, 1].set_xticks(range(len(track_cat_counts)))
    axes[1, 1].set_xticklabels(track_cat_counts.index, rotation=45)
    axes[1, 1].set_ylabel('Number of Artists')
    axes[1, 1].set_title('Track Count Categories')
    axes[1, 1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('categorical_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Categorical distribution plots saved as 'categorical_distribution.png'")

def create_numerical_plots(df, numerical_cols):
    """Create histograms for numerical features"""
    fig, axes = plt.subplots(3, 3, figsize=(18, 15))
    fig.suptitle('Distribution of Numerical Features', fontsize=16, fontweight='bold')
    
    # Flatten axes for easier iteration
    axes = axes.flatten()
    
    # Plot histograms for each numerical feature
    for i, col in enumerate(numerical_cols):
        if i < len(axes):
            # Create histogram
            axes[i].hist(df[col], bins=30, alpha=0.7, edgecolor='black')
            axes[i].set_title(f'{col.replace("_", " ").title()}')
            axes[i].set_xlabel(col)
            axes[i].set_ylabel('Frequency')
            axes[i].grid(axis='y', alpha=0.3)
            
            # Add statistics text
            mean_val = df[col].mean()
            median_val = df[col].median()
            axes[i].axvline(mean_val, color='red', linestyle='--', alpha=0.8, label=f'Mean: {mean_val:.2f}')
            axes[i].axvline(median_val, color='green', linestyle='--', alpha=0.8, label=f'Median: {median_val:.2f}')
            axes[i].legend(fontsize=8)
    
    # Remove empty subplot
    if len(numerical_cols) < len(axes):
        axes[-1].remove()
    
    plt.tight_layout()
    plt.savefig('numerical_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Numerical distribution plots saved as 'numerical_distribution.png'")
    
    # Print skewness and kurtosis
    print("\nDistribution Statistics:")
    for col in numerical_cols:
        skewness = stats.skew(df[col])
        kurtosis = stats.kurtosis(df[col])
        print(f"{col:20s} | Skewness: {skewness:7.2f} | Kurtosis: {kurtosis:7.2f}")

def create_box_plots(df, numerical_cols):
    """Create box plots to identify outliers"""
    fig, axes = plt.subplots(2, 4, figsize=(20, 10))
    fig.suptitle('Box Plots for Outlier Detection', fontsize=16, fontweight='bold')
    
    axes = axes.flatten()
    
    for i, col in enumerate(numerical_cols):
        if i < len(axes):
            # Create box plot
            box = axes[i].boxplot(df[col], patch_artist=True)
            box['boxes'][0].set_facecolor('lightblue')
            axes[i].set_title(f'{col.replace("_", " ").title()}')
            axes[i].set_ylabel('Value')
            axes[i].grid(axis='y', alpha=0.3)
            
            # Add outlier count
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)][col]
            axes[i].text(0.02, 0.98, f'Outliers: {len(outliers)}', 
                        transform=axes[i].transAxes, va='top', fontsize=10,
                        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('box_plots_outliers.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Box plots saved as 'box_plots_outliers.png'")
    
    # Print outlier details
    print("\nOutlier Analysis:")
    for col in numerical_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)][col]
        print(f"{col:20s} | Outliers: {len(outliers):3d} ({len(outliers)/len(df)*100:5.1f}%)")

def create_correlation_analysis(df, numerical_cols):
    """Create correlation matrix and heatmap"""
    correlation_matrix = df[numerical_cols].corr()
    
    plt.figure(figsize=(12, 10))
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', center=0,
                square=True, fmt='.2f', cbar_kws={"shrink": .8})
    plt.title('Correlation Matrix of Numerical Features', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Correlation matrix saved as 'correlation_matrix.png'")
    
    # Print strong correlations
    print("\nStrong Correlations (|r| > 0.5):")
    for i in range(len(correlation_matrix.columns)):
        for j in range(i+1, len(correlation_matrix.columns)):
            corr_val = correlation_matrix.iloc[i, j]
            if abs(corr_val) > 0.5:
                print(f"{correlation_matrix.columns[i]:20s} ↔ {correlation_matrix.columns[j]:20s}: {corr_val:6.3f}")

def create_regional_analysis(df, numerical_cols):
    """Create regional analysis plots"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Regional Analysis of Artist Metrics', fontsize=16, fontweight='bold')
    
    # Average popularity by region
    region_popularity = df.groupby('region')['avg_popularity'].mean().sort_values(ascending=False)
    axes[0, 0].bar(range(len(region_popularity)), region_popularity.values)
    axes[0, 0].set_xticks(range(len(region_popularity)))
    axes[0, 0].set_xticklabels(region_popularity.index, rotation=45)
    axes[0, 0].set_ylabel('Average Popularity')
    axes[0, 0].set_title('Average Popularity by Region')
    axes[0, 0].grid(axis='y', alpha=0.3)
    
    # Average track count by region
    region_tracks = df.groupby('region')['track_count'].mean().sort_values(ascending=False)
    axes[0, 1].bar(range(len(region_tracks)), region_tracks.values, color='orange')
    axes[0, 1].set_xticks(range(len(region_tracks)))
    axes[0, 1].set_xticklabels(region_tracks.index, rotation=45)
    axes[0, 1].set_ylabel('Average Track Count')
    axes[0, 1].set_title('Average Track Count by Region')
    axes[0, 1].grid(axis='y', alpha=0.3)
    
    # Hit ratio by region
    region_hit_ratio = df.groupby('region')['hit_ratio'].mean().sort_values(ascending=False)
    axes[1, 0].bar(range(len(region_hit_ratio)), region_hit_ratio.values, color='green')
    axes[1, 0].set_xticks(range(len(region_hit_ratio)))
    axes[1, 0].set_xticklabels(region_hit_ratio.index, rotation=45)
    axes[1, 0].set_ylabel('Average Hit Ratio')
    axes[1, 0].set_title('Average Hit Ratio by Region')
    axes[1, 0].grid(axis='y', alpha=0.3)
    
    # Number of artists by region
    region_count = df['region'].value_counts()
    axes[1, 1].pie(region_count.values, labels=region_count.index, autopct='%1.1f%%')
    axes[1, 1].set_title('Artist Count by Region')
    
    plt.tight_layout()
    plt.savefig('regional_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Regional analysis plots saved as 'regional_analysis.png'")
    
    # Print regional statistics
    print("\nRegional Statistics:")
    regional_stats = df.groupby('region')[numerical_cols].agg(['mean', 'std', 'count']).round(2)
    print(regional_stats)

def create_top_performers_analysis(df):
    """Create top performers analysis"""
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    fig.suptitle('Top Performers Analysis', fontsize=16, fontweight='bold')
    
    # Top 10 artists by track count
    top_tracks = df.nlargest(10, 'track_count')[['artist_name', 'track_count', 'country']]
    axes[0, 0].barh(range(len(top_tracks)), top_tracks['track_count'])
    axes[0, 0].set_yticks(range(len(top_tracks)))
    axes[0, 0].set_yticklabels([f"{name} ({country})" for name, country in zip(top_tracks['artist_name'], top_tracks['country'])])
    axes[0, 0].set_xlabel('Track Count')
    axes[0, 0].set_title('Top 10 Artists by Track Count')
    axes[0, 0].grid(axis='x', alpha=0.3)
    
    # Top 10 artists by average popularity
    top_popularity = df.nlargest(10, 'avg_popularity')[['artist_name', 'avg_popularity', 'country']]
    axes[0, 1].barh(range(len(top_popularity)), top_popularity['avg_popularity'])
    axes[0, 1].set_yticks(range(len(top_popularity)))
    axes[0, 1].set_yticklabels([f"{name} ({country})" for name, country in zip(top_popularity['artist_name'], top_popularity['country'])])
    axes[0, 1].set_xlabel('Average Popularity')
    axes[0, 1].set_title('Top 10 Artists by Average Popularity')
    axes[0, 1].grid(axis='x', alpha=0.3)
    
    # Top 10 artists by hit count
    top_hits = df.nlargest(10, 'hit_count')[['artist_name', 'hit_count', 'country']]
    axes[1, 0].barh(range(len(top_hits)), top_hits['hit_count'])
    axes[1, 0].set_yticks(range(len(top_hits)))
    axes[1, 0].set_yticklabels([f"{name} ({country})" for name, country in zip(top_hits['artist_name'], top_hits['country'])])
    axes[1, 0].set_xlabel('Hit Count')
    axes[1, 0].set_title('Top 10 Artists by Hit Count')
    axes[1, 0].grid(axis='x', alpha=0.3)
    
    # Top 10 artists by hit ratio
    top_hit_ratio = df.nlargest(10, 'hit_ratio')[['artist_name', 'hit_ratio', 'country']]
    axes[1, 1].barh(range(len(top_hit_ratio)), top_hit_ratio['hit_ratio'])
    axes[1, 1].set_yticks(range(len(top_hit_ratio)))
    axes[1, 1].set_yticklabels([f"{name} ({country})" for name, country in zip(top_hit_ratio['artist_name'], top_hit_ratio['country'])])
    axes[1, 1].set_xlabel('Hit Ratio')
    axes[1, 1].set_title('Top 10 Artists by Hit Ratio')
    axes[1, 1].grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('top_performers.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Top performers analysis saved as 'top_performers.png'")
    
    # Display top performers tables
    print("\nTop 10 Artists by Track Count:")
    print(top_tracks)
    
    print("\nTop 10 Artists by Average Popularity:")
    print(top_popularity)

def generate_summary(df, numerical_cols):
    """Generate comprehensive summary"""
    print("\n" + "=" * 80)
    print("ARTIST DATASET FEATURE DISTRIBUTION SUMMARY")
    print("=" * 80)
    
    print(f"\nDataset Overview:")
    print(f"- Total Artists: {len(df):,}")
    print(f"- Total Features: {len(df.columns)}")
    print(f"- Countries Represented: {df['country'].nunique()}")
    print(f"- Regions Covered: {df['region'].nunique()}")
    
    print(f"\nKey Metrics Summary:")
    for col in numerical_cols:
        print(f"- {col.replace('_', ' ').title():20s}: Mean={df[col].mean():7.2f}, Median={df[col].median():7.2f}, Std={df[col].std():7.2f}")
    
    print(f"\nTop Countries by Artist Count:")
    country_counts = df['country'].value_counts().head(5)
    for country, count in country_counts.items():
        print(f"- {country:20s}: {count:3d} artists ({count/len(df)*100:5.1f}%)")
    
    print(f"\nRegional Performance:")
    for region in df['region'].unique():
        region_data = df[df['region'] == region]
        print(f"- {region:15s}: {len(region_data):3d} artists, Avg Popularity: {region_data['avg_popularity'].mean():5.1f}, Avg Hit Ratio: {region_data['hit_ratio'].mean():5.3f}")
    
    print(f"\nNotable Insights:")
    # Calculate some interesting insights
    high_popularity = df[df['avg_popularity'] > 50]
    multi_hit_artists = df[df['hit_count'] > 5]
    prolific_artists = df[df['track_count'] > 100]
    
    print(f"- Artists with High Popularity (>50): {len(high_popularity)} ({len(high_popularity)/len(df)*100:.1f}%)")
    print(f"- Multi-Hit Artists (>5 hits): {len(multi_hit_artists)} ({len(multi_hit_artists)/len(df)*100:.1f}%)")
    print(f"- Prolific Artists (>100 tracks): {len(prolific_artists)} ({len(prolific_artists)/len(df)*100:.1f}%)")
    
    if len(high_popularity) > 0:
        print(f"- Highest Average Popularity: {df['avg_popularity'].max():.1f}")
    if len(multi_hit_artists) > 0:
        print(f"- Highest Hit Count: {df['hit_count'].max()}")
    print(f"- Highest Track Count: {df['track_count'].max()}")

if __name__ == "__main__":
    main()
