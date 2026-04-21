"""
Utilities Module - Statistics, Search, and Export functions
"""

import pandas as pd
from datetime import datetime, timedelta
import json


class StatisticsGenerator:
    """Generate statistical summaries"""
    
    @staticmethod
    def generate_quick_stats(df):
        """Generate quick statistics for dashboard"""
        stats = {
            'total_transactions': len(df),
            'total_revenue': float(df['Price'].sum()),
            'average_order_value': float(df['Price'].mean()),
            'total_quantity_sold': int(df['Quantity'].sum()),
            'completed_orders': int((df['Status'] == 'Completed').sum()) if 'Status' in df.columns else 0,
        }
        
        # Calculate completion rate
        if 'Status' in df.columns:
            stats['completion_rate'] = float(
                (df['Status'] == 'Completed').sum() / len(df) * 100
            )
        
        # Top category
        if 'Category' in df.columns:
            stats['top_category'] = df.groupby('Category')['Price'].sum().idxmax()
        
        # Top customer age group
        if 'Customer_Age' in df.columns:
            stats['avg_customer_age'] = float(df['Customer_Age'].mean())
        
        return stats
    
    @staticmethod
    def generate_category_stats(df):
        """Generate statistics by category"""
        if 'Category' not in df.columns:
            return {}
        
        category_stats = df.groupby('Category').agg({
            'Transaction_ID': 'count',
            'Price': ['sum', 'mean'],
            'Quantity': 'sum'
        }).round(2)
        
        result = {}
        for category in df['Category'].unique():
            cat_data = df[df['Category'] == category]
            result[category] = {
                'order_count': int(cat_data['Transaction_ID'].count()),
                'total_revenue': float(cat_data['Price'].sum()),
                'avg_order_value': float(cat_data['Price'].mean()),
                'quantity_sold': int(cat_data['Quantity'].sum())
            }
        
        return result
    
    @staticmethod
    def generate_date_range_stats(df, start_date, end_date):
        """Generate statistics for a date range"""
        if 'Date' not in df.columns:
            return {}
        
        df['Date'] = pd.to_datetime(df['Date'])
        mask = (df['Date'] >= start_date) & (df['Date'] <= end_date)
        filtered = df[mask]
        
        return {
            'date_range': f"{start_date} to {end_date}",
            'transactions': len(filtered),
            'revenue': float(filtered['Price'].sum()),
            'avg_transaction': float(filtered['Price'].mean())
        }


class SearchAndFilter:
    """Search and filter functionality"""
    
    @staticmethod
    def search_products(df, query):
        """Search for products"""
        if 'Product' not in df.columns:
            return pd.DataFrame()
        
        return df[df['Product'].str.contains(query, case=False, na=False)]
    
    @staticmethod
    def search_customers(df, query):
        """Search for customers by name"""
        if 'Customer_Name' not in df.columns:
            return pd.DataFrame()
        
        return df[df['Customer_Name'].str.contains(query, case=False, na=False)]
    
    @staticmethod
    def filter_by_category(df, category):
        """Filter by category"""
        if 'Category' not in df.columns:
            return pd.DataFrame()
        
        return df[df['Category'] == category]
    
    @staticmethod
    def filter_by_date_range(df, start_date, end_date):
        """Filter by date range"""
        if 'Date' not in df.columns:
            return pd.DataFrame()
        
        df = df.copy()
        df['Date'] = pd.to_datetime(df['Date'])
        start_date = pd.to_datetime(start_date)
        end_date = pd.to_datetime(end_date)
        
        return df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
    
    @staticmethod
    def filter_by_status(df, status):
        """Filter by order status"""
        if 'Status' not in df.columns:
            return pd.DataFrame()
        
        return df[df['Status'] == status]
    
    @staticmethod
    def filter_by_price_range(df, min_price, max_price):
        """Filter by price range"""
        return df[(df['Price'] >= min_price) & (df['Price'] <= max_price)]
    
    @staticmethod
    def combined_filter(df, filters):
        """
        Apply multiple filters
        filters = {
            'category': 'Electronics',
            'start_date': '2026-01-01',
            'end_date': '2026-01-31',
            'status': 'Completed'
        }
        """
        result = df.copy()
        
        if 'category' in filters and filters['category']:
            result = SearchAndFilter.filter_by_category(result, filters['category'])
        
        if 'start_date' in filters and 'end_date' in filters:
            result = SearchAndFilter.filter_by_date_range(
                result, filters['start_date'], filters['end_date']
            )
        
        if 'status' in filters and filters['status']:
            result = SearchAndFilter.filter_by_status(result, filters['status'])
        
        return result


class DataExporter:
    """Export data to various formats"""
    
    @staticmethod
    def export_to_csv(df, filename):
        """Export to CSV"""
        df.to_csv(filename, index=False)
        return f"Exported to {filename}"
    
    @staticmethod
    def export_to_json(df, filename):
        """Export to JSON"""
        df.to_json(filename, orient='records', indent=2)
        return f"Exported to {filename}"
    
    @staticmethod
    def export_to_excel(df, filename):
        """Export to Excel (requires openpyxl)"""
        try:
            df.to_excel(filename, index=False)
            return f"Exported to {filename}"
        except ImportError:
            return "Error: openpyxl not installed. Use: pip install openpyxl"
    
    @staticmethod
    def export_statistics_report(stats, filename):
        """Export statistics report to JSON"""
        with open(filename, 'w') as f:
            json.dump(stats, f, indent=2)
        return f"Statistics report exported to {filename}"


if __name__ == "__main__":
    # Test utilities
    from data_sanitizer import clean_sales_data
    
    df_clean, _ = clean_sales_data("sales_data.csv")
    
    # Test statistics
    print("="*50)
    print("QUICK STATISTICS")
    print("="*50)
    stats = StatisticsGenerator.generate_quick_stats(df_clean)
    for key, value in stats.items():
        print(f"{key}: {value}")
    
    # Test search
    print("\n" + "="*50)
    print("SEARCH TEST: 'Laptop'")
    print("="*50)
    results = SearchAndFilter.search_products(df_clean, "Laptop")
    print(results)
    
    # Test filter
    print("\n" + "="*50)
    print("FILTER TEST: Category = 'Electronics'")
    print("="*50)
    results = SearchAndFilter.filter_by_category(df_clean, "Electronics")
    print(f"Found {len(results)} records")
