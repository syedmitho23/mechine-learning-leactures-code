# 🎯 Sales Analytics Tool - Complete AI/ML/DL Project

A professional sales data analytics application featuring data cleaning, dynamic filtering, AI recommendations, and interactive visualizations.

## ✨ Features

### 1. **Data Sanitizer (Pandas Cleaning)** ✅
- Remove duplicate transactions
- Handle missing values intelligently (median, mode filling)
- Convert to appropriate data types
- Clean and standardize string data
- Remove statistical outliers
- Automatic cleaning report

### 2. **Dynamic Filtering via Flask (UI)** ✅
- Filter by **Category** (Electronics, Furniture, Clothing)
- Filter by **Date Range**
- Filter by **Order Status** (Completed, Pending)
- Filter by **Price Range**
- Combined multi-filter support
- Real-time filtering with AJAX

### 3. **AI Logic - Recommendation Engine** ✅
- **Category Performance Analysis** - Identifies top-performing categories
- **Sales Trends Analysis** - Monitors order completion rates
- **Customer Segmentation** - Analyzes spending by age groups
- **Product Recommendations** - Suggests best sellers for bundling
- **Inventory Alerts** - Flags low-stock items
- Actionable business insights with priority levels

### 4. **Automated Statistical Summary** ✅
- **Quick Stats Dashboard**:
  - Total Revenue
  - Total Transactions
  - Average Order Value
  - Total Quantity Sold
  - Order Completion Rate
  - Top Category
  - Average Customer Age
- **Category-wise Statistics**
- **Date Range Analysis**

### 5. **File Export Capability** ✅
- Export to **CSV** format
- Export to **JSON** format
- Export statistics reports
- Download directly from dashboard

### 6. **Search Functionality** ✅
- **Product Search** - Find products by name
- **Customer Search** - Find customers by name
- Instant results with highlighted matches
- Case-insensitive searching

### 7. **Interactive Visualizations** ✅
- **Bar Chart** - Revenue by Category
- **Doughnut Chart** - Order Status Distribution
- **Bar Chart** - Top 10 Products by Quantity
- **Line Charts** - Sales trends over time
- **Progress Bars** - Percentage distributions
- Real-time chart updates with Chart.js

## 📋 Project Structure

```
sales_tool_project/
├── app.py                          # Main Flask application
├── data_sanitizer.py              # Pandas data cleaning module
├── recommendation_engine.py        # AI recommendation logic
├── utilities.py                    # Statistics, search, export functions
├── requirements.txt                # Python dependencies
├── sales_data.csv                  # Sample raw sales data
├── README.md                       # This file
└── templates/
    ├── base.html                  # Base template with navigation
    ├── dashboard.html             # Main analytics dashboard
    ├── upload.html                # File upload page
    ├── data_browser.html          # Data exploration & search
    ├── analytics.html             # Advanced analytics with charts
    ├── 404.html                   # 404 error page
    └── 500.html                   # 500 error page
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone/Navigate to project folder**
```bash
cd sales_tool_project
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Access the application**
Open your browser and go to: `http://localhost:5000`

## 📊 Usage Guide

### Step 1: Upload Data
1. Navigate to **Upload** page
2. Select your CSV file (or download the sample)
3. The system will automatically:
   - Remove duplicates
   - Fill missing values
   - Convert data types
   - Clean strings

### Step 2: View Dashboard
- See real-time statistics
- View revenue by category
- Check order completion rates
- Read AI recommendations

### Step 3: Explore Data
- **Data Browser**: View all records with pagination
- **Search**: Find specific products or customers
- **Filter**: Apply category, date, and status filters
- **Analytics**: View interactive charts

### Step 4: Export Results
- Download filtered/processed data as **CSV** or **JSON**
- Share results with team members

## 🤖 AI Recommendations

The recommendation engine analyzes your data and provides:

- ⭐ **HIGH PRIORITY** actions (focus on top performers)
- ✅ **GROWTH OPPORTUNITY** insights (leverage strengths)
- ⚠️ **ACTION NEEDED** alerts (address issues)
- 📦 **PRODUCT INSIGHTS** (bundling opportunities)
- 📉 **INVENTORY WARNINGS** (stock management)

Example recommendations:
```
🎯 Focus on 'Electronics' category - Generated $8400 in revenue
✅ 86.7% order completion rate - Maintain current fulfillment
👥 Target 'Mid (31-45)' customers - they're top spenders
📦 'Laptop' is your best seller with 15 units sold
📉 Low stock detected for: USB Cable, Mouse
```

## 📈 Visualizations

### Dashboard Charts
- **Revenue by Category** (Bar Chart)
- **Order Status Distribution** (Doughnut Chart)
- **Category Performance Table**

### Analytics Page
- Switch between multiple chart types
- View detailed statistics
- Export insights as data

## 🔍 Search & Filter

### Quick Search
- Search products by name
- Search customers by name
- Instant results

### Advanced Filters
- **By Category**: Select any category
- **By Date Range**: Pick start and end dates
- **By Status**: Completed or Pending
- **By Price Range**: Set min/max price

## 📥 Sample Data Format

Your CSV should contain these columns:
```
Transaction_ID,Date,Category,Product,Quantity,Price,Customer_Age,Customer_Name,Region,Status
S001,2026-01-05,Electronics,Laptop,1,1200,35,John Smith,North,Completed
```

### Column Details
| Column | Type | Example |
|--------|------|---------|
| Transaction_ID | String | S001 |
| Date | YYYY-MM-DD | 2026-01-05 |
| Category | String | Electronics, Furniture, Clothing |
| Product | String | Laptop, Chair, Shirt |
| Quantity | Integer | 5 |
| Price | Number | 1200.00 |
| Customer_Age | Integer | 35 |
| Customer_Name | String | John Smith |
| Region | String | North, South, East, West |
| Status | String | Completed, Pending |

## 🛠️ Module Documentation

### data_sanitizer.py
```python
from data_sanitizer import clean_sales_data

# Clean your data
df_clean, report = clean_sales_data("raw_data.csv", "cleaned_data.csv")

# Get cleaning statistics
print(report)
# Output: {'duplicates_removed': 2, 'missing_values_filled': 5, ...}
```

### recommendation_engine.py
```python
from recommendation_engine import get_ai_recommendations

# Generate recommendations
recommendations = get_ai_recommendations(cleaned_df)

# Get results
for rec in recommendations['recommendations']:
    print(rec)
```

### utilities.py
```python
from utilities import StatisticsGenerator, SearchAndFilter, DataExporter

# Generate statistics
stats = StatisticsGenerator.generate_quick_stats(df)

# Search products
results = SearchAndFilter.search_products(df, "Laptop")

# Filter by category
electronics = SearchAndFilter.filter_by_category(df, "Electronics")

# Export data
DataExporter.export_to_csv(df, "output.csv")
```

## 🔧 Configuration

### Flask Settings (app.py)
```python
app.secret_key = 'your-secret-key'  # Change for production
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB upload limit
app.config['UPLOAD_FOLDER'] = 'uploads'
```

### Debug Mode
```python
if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

## 📊 Data Processing Pipeline

```
Raw Data (CSV)
    ↓
Remove Duplicates
    ↓
Handle Missing Values
    ↓
Clean Strings
    ↓
Convert Data Types
    ↓
Remove Outliers
    ↓
Cleaned Data
    ↓
├─→ Dashboard (Statistics & Charts)
├─→ AI Recommendations
├─→ Data Browser (Search & Filter)
├─→ Analytics (Interactive Visualizations)
└─→ Export (CSV/JSON)
```

## 🎨 UI/UX Features

- **Responsive Design** - Works on desktop, tablet, mobile
- **Bootstrap 5** - Modern, clean interface
- **Chart.js** - Interactive visualizations
- **Real-time Updates** - AJAX-based filtering and search
- **Toast Notifications** - User feedback on actions
- **Loading States** - Visual feedback during processing

## 🚨 Error Handling

- **404 Page** - User-friendly error page
- **500 Page** - Server error handling
- **Input Validation** - File type checking
- **Exception Handling** - Try-catch blocks in operations
- **Flash Messages** - Alert users to success/errors

## 📈 Performance Optimizations

- **Pagination** - Load data 20 rows at a time
- **Lazy Loading** - Charts load on-demand
- **Caching** - Efficient data storage
- **AJAX** - Non-page-reloading interactions
- **Limit Rows** - Max 100 rows in API responses

## 🔐 Security

- **Secret Key** - Flask session security
- **File Upload Validation** - Only CSV files allowed
- **Input Sanitization** - Safe file naming
- **File Size Limit** - 16MB maximum

## 📝 License

This project is open source and available for educational and commercial use.

## 🆘 Troubleshooting

### Port Already in Use
```bash
python app.py --port 5001
```

### Module Not Found
```bash
pip install -r requirements.txt --upgrade
```

### Data Not Showing
- Ensure CSV format matches sample structure
- Check for special characters in column names
- Verify file is not corrupted

### Charts Not Displaying
- Check browser console for JavaScript errors
- Ensure Chart.js CDN is accessible
- Clear browser cache and reload

## 📧 Support

For questions or issues, check the error messages and logs. The application provides detailed error messages to help troubleshoot.

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Data cleaning with Pandas
- ✅ Web development with Flask
- ✅ Data visualization with Chart.js
- ✅ Frontend development with Bootstrap & HTML/CSS
- ✅ AJAX/JavaScript for real-time interactions
- ✅ API design and RESTful endpoints
- ✅ Statistical analysis
- ✅ Database-like filtering and searching
- ✅ Error handling and validation
- ✅ Responsive UI/UX design

## 🚀 Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User authentication
- [ ] Real-time data streaming
- [ ] Advanced ML models for recommendations
- [ ] Mobile app version
- [ ] Email report scheduling
- [ ] Multi-language support
- [ ] Dark theme option

---

**Built with ❤️ for Data Analysis & Business Intelligence**
