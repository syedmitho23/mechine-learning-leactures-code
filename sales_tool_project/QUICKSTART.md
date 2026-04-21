# Sales Analytics Tool - Quick Start Guide

## 🚀 5-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Access the Web Interface
Open your browser and go to:
```
http://localhost:5000
```

---

## 📊 First-Time Usage

### Option A: Use Sample Data (Recommended)
1. Click **Upload** in the navigation
2. You'll see the upload form
3. Click **Download Sample CSV** button
4. Upload the downloaded file
5. The system will automatically clean it
6. Navigate to **Dashboard** to see statistics

### Option B: Upload Your Own Data
1. Prepare a CSV file matching this format:
   - Transaction_ID, Date, Category, Product
   - Quantity, Price, Customer_Age, Customer_Name
   - Region, Status

2. Click **Upload** and select your file
3. Wait for cleaning to complete
4. View results in the Dashboard

---

## 🎯 Features Overview

### Dashboard
- View real-time sales statistics
- See revenue by category
- Check order completion rates
- Read AI-powered recommendations

### Data Browser
- Search products and customers
- Filter by category, date, and status
- Browse all transactions
- Paginated table view

### Analytics
- Interactive bar and pie charts
- Category revenue analysis
- Product performance metrics
- Export-ready data insights

### Export
- Download processed data as CSV
- Export as JSON for APIs
- Get filtered results instantly

---

## 🤔 Tips & Tricks

### Dashboard Stats Explained
- **Total Revenue**: Sum of all order prices
- **Total Transactions**: Number of orders
- **Average Order Value**: Revenue / Transactions
- **Completion Rate**: Completed / Total (%)

### Using Filters
1. Select Category (e.g., "Electronics")
2. Pick a Date Range
3. Choose Status (Completed/Pending)
4. Click "Apply Filters"
5. Table updates instantly

### Finding Insights
1. Go to **Analytics** tab
2. Click different chart buttons
3. See detailed percentages below
4. Download data for reports

### Exporting Data
1. Dashboard -> Click Export dropdown
2. Choose CSV or JSON format
3. File downloads automatically
4. Use for presentations/reports

---

## 🆘 Troubleshooting

### "Port 5000 already in use"
```bash
# Change port number:
python app.py --port 5001
```

### "Module not found" error
```bash
# Reinstall dependencies:
pip install --upgrade -r requirements.txt
```

### Charts not displaying
- Clear browser cache (Ctrl+Shift+Del)
- Try a different browser
- Disable browser extensions
- Check internet connection

### Upload fails
- Ensure CSV format is correct
- Check file size (max 16MB)
- Verify column names match sample
- No special characters in filename

---

## 📋 File Format Requirements

### Required Columns (in any order)
```
Transaction_ID - Unique identifier (e.g., S001)
Date - Format: YYYY-MM-DD (e.g., 2026-01-05)
Category - Product category (Electronics, Furniture, etc.)
Product - Product name (e.g., Laptop, Chair)
Quantity - Number of units (integer)
Price - Unit price (decimal, e.g., 1200.00)
Customer_Age - Customer age (integer, can be blank)
Customer_Name - Customer name (can be blank)
Region - Geographic region (North, South, East, West)
Status - Order status (Completed, Pending)
```

### Example Valid Data
```csv
Transaction_ID,Date,Category,Product,Quantity,Price,Customer_Age,Customer_Name,Region,Status
S001,2026-01-05,Electronics,Laptop,1,1200,35,John Smith,North,Completed
S002,2026-01-06,Furniture,Chair,5,150,,Jane Doe,South,Pending
```

---

## 🔍 What the App Does Automatically

### Data Cleaning
✅ Removes duplicate transactions
✅ Fills missing values smartly
✅ Converts data to correct types
✅ Cleans up malformed text
✅ Removes statistical outliers

### AI Analysis
✅ Identifies top-performing categories
✅ Tracks sales trends
✅ Segments customers by age
✅ Recommends best-selling products
✅ Alerts about low inventory

### Visualizations
✅ Revenue by category charts
✅ Order status distribution
✅ Top products rankings
✅ Interactive dashboard stats

---

## 🎓 Learning Projects

Use this tool to learn:
- **Data Science**: Clean messy data with Pandas
- **Backend**: Build APIs with Flask
- **Frontend**: Create interactive dashboards
- **Business Analytics**: Analyze sales trends
- **Machine Learning**: Use recommendation engine

---

## 📞 Getting Help

### Check Error Messages
- Flask shows detailed error descriptions
- HTML pages display user-friendly alerts
- Browser console (F12) shows JavaScript errors

### Review Code Documentation
- `app.py` - Route documentation
- `data_sanitizer.py` - Cleaning logic
- `recommendation_engine.py` - AI insights
- `utilities.py` - Helper functions

### Test with Sample Data
- Always test with `sales_data.csv` first
- Verify format with columns shown
- Check sample output to understand expectations

---

## 🔄 Typical Workflow

```
1. Start App
   ↓
2. Upload CSV
   ↓
3. System Cleans Data
   ↓
4. View Dashboard
   ↓
5. Explore with Data Browser
   ↓
6. Check Analytics & Charts
   ↓
7. Export Results
   ↓
8. Share Insights
```

---

## 💾 File Organization

```
sales_tool_project/
├── app.py                   # Main application
├── data_sanitizer.py       # Data cleaning
├── recommendation_engine.py # AI logic
├── utilities.py            # Helper functions
├── requirements.txt        # Dependencies
├── setup.py               # Setup script
├── sales_data.csv         # Sample data
├── README.md              # Full documentation
├── QUICKSTART.md          # This file
└── templates/
    ├── base.html          # Layout template
    ├── dashboard.html     # Main page
    ├── upload.html        # Upload page
    ├── data_browser.html  # Search & filter
    ├── analytics.html     # Charts
    ├── 404.html           # Error page
    └── 500.html           # Error page
```

---

## 🎉 You're All Set!

Your Sales Analytics Tool is ready to use. Start by:

1. **python app.py**
2. **http://localhost:5000**
3. **Upload your data**
4. **Start analyzing!**

Happy analyzing! 📊✨

For detailed documentation, see README.md
