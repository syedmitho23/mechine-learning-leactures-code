"""
Configuration and Constants for Sales Analytics Tool
Modify these settings to customize the application
"""

# ==================== FLASK CONFIGURATION ====================

FLASK_config = {
    'SECRET_KEY': 'sales-tool-secret-key-change-in-production',
    'DEBUG': True,
    'PORT': 5000,
    'HOST': '127.0.0.1',
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024,  # 16MB file upload limit
}

# ==================== DATABASE CONFIGURATION ====================

# File paths
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv', 'xlsx'}
SAMPLE_DATA_PATH = 'sales_data.csv'

# ==================== DATA PROCESSING ====================

# Data cleaning settings
DATA_CLEANING_CONFIG = {
    'remove_duplicates': True,
    'handle_missing_values': True,
    'convert_data_types': True,
    'clean_strings': True,
    'remove_outliers': True,
    'outlier_threshold': 3,  # Standard deviations
}

# Data type conversions
DATA_TYPE_MAPPING = {
    'Date': 'datetime64[ns]',
    'Quantity': 'int32',
    'Price': 'float64',
    'Customer_Age': 'int32',
}

# String columns to clean
STRING_COLUMNS = ['Category', 'Product', 'Region', 'Status']

# Missing value filling strategy
MISSING_VALUE_STRATEGY = {
    'numeric': 'median',  # Use median for numeric columns
    'categorical': 'mode',  # Use mode for categorical columns
}

# ==================== RECOMMENDATION ENGINE ====================

RECOMMENDATION_CONFIG = {
    'enable_category_analysis': True,
    'enable_trend_analysis': True,
    'enable_segment_analysis': True,
    'enable_product_recommendations': True,
    'enable_inventory_alerts': True,
    'low_quantity_threshold': 3,  # Alert if quantity < this
    'recent_days_window': 10,  # Days for "recent" analysis
}

# Recommendation priorities
RECOMMENDATION_PRIORITIES = {
    'HIGH': '🎯 HIGH PRIORITY',
    'GROWTH': '✅ GROWTH OPPORTUNITY',
    'ACTION': '⚠️ ACTION NEEDED',
    'INSIGHT': '💡 INSIGHT',
    'ALERT': '📉 ALERT',
}

# ==================== STATISTICS CONFIGURATION ====================

STATISTICS_CONFIG = {
    'enable_quick_stats': True,
    'enable_category_stats': True,
    'enable_date_range_stats': True,
    'decimal_places': 2,  # Round to 2 decimal places
}

# ==================== VISUALIZATION CONFIGURATION ====================

CHART_CONFIG = {
    'theme': 'light',  # light or dark
    'responsive': True,
    'animation_duration': 500,  # milliseconds
    'colors': [
        '#FF6384',  # Red
        '#36A2EB',  # Blue
        '#FFCE56',  # Yellow
        '#4BC0C0',  # Green
        '#9966FF',  # Purple
        '#FF9F40',  # Orange
        '#63FF84',  # Light Green
        '#8463FF',  # indigo
        '#FF6384',  # Pink
        '#84FFD9',  # Cyan
    ]
}

# Chart default heights
CHART_HEIGHTS = {
    'dashboard': 400,
    'analytics': 500,
    'detail': 300,
}

# ==================== PAGINATION ====================

PAGINATION_CONFIG = {
    'rows_per_page': 20,
    'max_api_response': 100,  # Max rows to return in APIs
}

# ==================== SEARCH & FILTER ====================

SEARCH_CONFIG = {
    'case_sensitive': False,
    'min_query_length': 1,
    'max_results': 1000,
}

FILTER_CONFIG = {
    'enable_category_filter': True,
    'enable_date_filter': True,
    'enable_status_filter': True,
    'enable_price_filter': True,
    'enable_age_filter': False,
}

# ==================== EXPORT CONFIGURATION ====================

EXPORT_CONFIG = {
    'enable_csv_export': True,
    'enable_json_export': True,
    'enable_excel_export': False,  # Requires openpyxl
    'timestamp_format': '%Y%m%d_%H%M%S',
}

# ==================== CATEGORIES & REGIONS ====================

# Valid product categories
VALID_CATEGORIES = [
    'Electronics',
    'Furniture',
    'Clothing',
    'Home & Garden',
    'Sports',
    'Books',
    'Other'
]

# Valid regions
VALID_REGIONS = [
    'North',
    'South',
    'East',
    'West',
    'Central'
]

# Valid order statuses
VALID_STATUSES = [
    'Completed',
    'Pending',
    'Cancelled',
    'Processing'
]

# ==================== UI CONFIGURATION ====================

UI_CONFIG = {
    'app_name': 'Sales Analytics Tool',
    'app_version': '1.0.0',
    'company': 'Your Company',
    'year': '2026',
    
    # Colors
    'primary_color': '#2c3e50',
    'secondary_color': '#3498db',
    'success_color': '#27ae60',
    'danger_color': '#e74c3c',
    'warning_color': '#f39c12',
    
    # Features
    'show_recommendations': True,
    'show_statistics': True,
    'show_charts': True,
    'show_export': True,
    'show_search': True,
    'show_filters': True,
}

# ==================== NAV ITEMS ====================

NAV_ITEMS = [
    {'name': 'Dashboard', 'icon': 'speedometer2', 'url': 'dashboard'},
    {'name': 'Data Browser', 'icon': 'table', 'url': 'data_browser'},
    {'name': 'Analytics', 'icon': 'bar-chart', 'url': 'analytics'},
    {'name': 'Upload', 'icon': 'upload', 'url': 'upload'},
]

# ==================== LOG CONFIGURATION ====================

LOG_CONFIG = {
    'enable_logging': True,
    'log_file': 'sales_tool.log',
    'log_level': 'INFO',  # DEBUG, INFO, WARNING, ERROR, CRITICAL
}

# ==================== MESSAGING ====================

MESSAGES = {
    'success_upload': 'File uploaded successfully!',
    'error_upload': 'Error uploading file. Please try again.',
    'error_invalid_format': 'Invalid file format. CVS file required.',
    'error_no_file': 'No file selected.',
    'success_export': 'Data exported successfully!',
    'error_export': 'Error exporting data.',
    'no_data': 'No data available.',
    'loading': 'Loading data...',
    'processing': 'Processing your request...',
}

# ==================== FEATURE FLAGS ====================

FEATURES = {
    'enable_data_sanitizer': True,
    'enable_recommendations': True,
    'enable_statistics': True,
    'enable_visualizations': True,
    'enable_search': True,
    'enable_filters': True,
    'enable_export': True,
    'enable_api': True,
}

# ==================== DATABASE (Future) ====================

DATABASE_CONFIG = {
    'type': 'sqlite',  # sqlite, postgresql, mysql
    'name': 'sales_analytics.db',
    'host': 'localhost',
    'port': 5432,
    'user': 'admin',
    'password': 'password',
}

# ==================== EMAIL (Future) ====================

EMAIL_CONFIG = {
    'enabled': False,
    'sender': 'noreply@example.com',
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'username': 'your-email@gmail.com',
    'password': 'your-app-password',
}

# ==================== API CONFIGURATION ====================

API_CONFIG = {
    'version': 'v1',
    'rate_limit': 100,  # requests per minute
    'timeout': 30,  # seconds
    'enable_cors': True,
}

# ==================== FUNCTION: Load Configuration ====================

def get_config(key, default=None):
    """
    Get configuration value by key
    Supports nested keys with dot notation: 'CHART_CONFIG.theme'
    """
    if '.' in key:
        parts = key.split('.')
        obj = globals().get(parts[0], {})
        for part in parts[1:]:
            obj = obj.get(part, {})
        return obj or default
    return globals().get(key, default)


def print_config():
    """Print all configuration settings"""
    print("\n" + "="*50)
    print("SALES ANALYTICS TOOL - CONFIGURATION")
    print("="*50 + "\n")
    
    configs = [
        ('Flask', FLASK_config),
        ('Data Cleaning', DATA_CLEANING_CONFIG),
        ('Recommendations', RECOMMENDATION_CONFIG),
        ('Charts', CHART_CONFIG),
        ('Pagination', PAGINATION_CONFIG),
        ('Export', EXPORT_CONFIG),
        ('UI', UI_CONFIG),
        ('Features', FEATURES),
    ]
    
    for name, config in configs:
        print(f"\n{name}:")
        for key, value in config.items():
            print(f"  {key}: {value}")


if __name__ == "__main__":
    # Print all configurations
    print_config()
