"""
Data Sanitizer Module - Handles data cleaning and preprocessing
Features:
- Remove duplicates
- Handle missing values
- Data type conversion
- String replacement
"""

import pandas as pd
import numpy as np
from datetime import datetime


class DataSanitizer:
    """Cleans and sanitizes raw sales data"""
    
    def __init__(self, filepath):
        """Load data from CSV"""
        self.raw_df = pd.read_csv(filepath)
        self.df = self.raw_df.copy()
        self.cleaning_report = {}
    
    def remove_duplicates(self):
        """Remove duplicate rows"""
        initial_count = len(self.df)
        # Keep first occurrence of duplicate Transaction_IDs
        self.df = self.df.drop_duplicates(subset=['Transaction_ID'], keep='first')
        removed = initial_count - len(self.df)
        self.cleaning_report['duplicates_removed'] = removed
        print(f"✓ Removed {removed} duplicate records")
        return self
    
    def handle_missing_values(self):
        """Handle missing values intelligently"""
        missing_before = self.df.isnull().sum().sum()
        
        # Fill missing Customer_Name
        self.df['Customer_Name'] = self.df['Customer_Name'].fillna('Unknown Customer')
        
        # Fill missing Customer_Age with median
        median_age = self.df['Customer_Age'].median()
        self.df['Customer_Age'] = self.df['Customer_Age'].fillna(median_age)
        
        # Fill missing Region with mode (most common)
        mode_region = self.df['Region'].mode()[0] if not self.df['Region'].mode().empty else 'Unknown'
        self.df['Region'] = self.df['Region'].fillna(mode_region)
        
        missing_after = self.df.isnull().sum().sum()
        self.cleaning_report['missing_values_filled'] = missing_before - missing_after
        print(f"✓ Filled {missing_before - missing_after} missing values")
        return self
    
    def convert_data_types(self):
        """Convert columns to appropriate data types"""
        conversions = {
            'Date': 'datetime64[ns]',
            'Quantity': 'int32',
            'Price': 'float64',
            'Customer_Age': 'int32'
        }
        
        for col, dtype in conversions.items():
            if col in self.df.columns:
                try:
                    self.df[col] = self.df[col].astype(dtype)
                except Exception as e:
                    print(f"⚠ Could not convert {col}: {str(e)}")
        
        self.cleaning_report['conversions_applied'] = len(conversions)
        print(f"✓ Applied {len(conversions)} data type conversions")
        return self
    
    def clean_strings(self):
        """Clean and standardize string data"""
        string_cols = ['Category', 'Product', 'Region', 'Status']
        
        for col in string_cols:
            if col in self.df.columns:
                # Strip whitespace and standardize case
                self.df[col] = self.df[col].str.strip().str.title()
        
        # Replace problematic strings
        self.df['Customer_Name'] = self.df['Customer_Name'].str.replace('Empty', 'Unknown Customer')
        
        self.cleaning_report['string_cleaning'] = True
        print(f"✓ Cleaned string data in {len(string_cols)} columns")
        return self
    
    def remove_outliers(self, threshold=3):
        """Remove statistical outliers (optional)"""
        initial_count = len(self.df)
        numeric_cols = ['Price', 'Quantity', 'Customer_Age']
        
        for col in numeric_cols:
            if col in self.df.columns:
                mean = self.df[col].mean()
                std = self.df[col].std()
                # Keep rows within 3 standard deviations
                self.df = self.df[
                    (self.df[col] <= mean + threshold * std) & 
                    (self.df[col] >= mean - threshold * std)
                ]
        
        removed = initial_count - len(self.df)
        self.cleaning_report['outliers_removed'] = removed
        print(f"✓ Removed {removed} outlier records")
        return self
    
    def get_cleaned_data(self):
        """Return cleaned dataframe"""
        return self.df
    
    def get_report(self):
        """Return cleaning report"""
        return self.cleaning_report
    
    def save_cleaned_data(self, filepath):
        """Save cleaned data to CSV"""
        self.df.to_csv(filepath, index=False)
        print(f"✓ Cleaned data saved to {filepath}")
        return self


def clean_sales_data(raw_csv_path, output_csv_path=None):
    """
    Complete data cleaning pipeline
    
    Args:
        raw_csv_path: Path to raw CSV file
        output_csv_path: Path to save cleaned data (optional)
    
    Returns:
        Cleaned DataFrame and cleaning report
    """
    sanitizer = DataSanitizer(raw_csv_path)
    
    # Apply all cleaning steps
    sanitizer.remove_duplicates() \
             .handle_missing_values() \
             .clean_strings() \
             .convert_data_types() \
             .remove_outliers()
    
    if output_csv_path:
        sanitizer.save_cleaned_data(output_csv_path)
    
    return sanitizer.get_cleaned_data(), sanitizer.get_report()


if __name__ == "__main__":
    # Test the sanitizer
    raw_path = "sales_data.csv"
    clean_path = "sales_data_cleaned.csv"
    
    df_clean, report = clean_sales_data(raw_path, clean_path)
    
    print("\n" + "="*50)
    print("CLEANING REPORT")
    print("="*50)
    for key, value in report.items():
        print(f"{key}: {value}")
    
    print("\n" + "="*50)
    print("DATA PREVIEW")
    print("="*50)
    print(df_clean.head(10))
    print(f"\nFinal shape: {df_clean.shape}")
