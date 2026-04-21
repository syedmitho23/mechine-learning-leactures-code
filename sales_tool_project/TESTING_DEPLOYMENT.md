# Testing & Deployment Guide

## 🧪 Testing the Application

### Pre-Flight Checks

```bash
# 1. Check Python version
python --version
# Expected: Python 3.7+

# 2. Check pip
pip --version
# Should show pip version

# 3. List installed packages
pip list | grep -i flask
pip list | grep -i pandas
```

### Installation Testing

```bash
# 1. Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install requirements
pip install -r requirements.txt

# 3. Verify installation
python -c "import flask, pandas, numpy; print('✅ All imports successful')"
```

### Module Testing

```bash
# Test each module independently

# 1. Test Data Sanitizer
python data_sanitizer.py
# Expected output: Cleaning report, data preview

# 2. Test Recommendation Engine
python recommendation_engine.py
# Expected output: AI recommendations list

# 3. Test Utilities
python utilities.py
# Expected output: Statistics, search results, filter demo
```

### Application Testing

```bash
# 1. Start the application
python app.py
# Expected: 
# - Running on http://127.0.0.1:5000
# - Debug mode: on
# - Debugger PIN

# 2. Test in browser
# Open: http://localhost:5000
# Expected: Dashboard page (may show "no data" or redirect to upload)

# 3. Test Upload Page
# Navigate to: http://localhost:5000/upload
# Expected: Upload form with sample data download option

# 4. Upload Sample Data
# Click "Download Sample CSV"
# Upload the downloaded file
# Expected: Success message, data cleaning report

# 5. Test Dashboard
# Should see:
# - Quick stats cards
# - Charts with data
# - AI recommendations
# - Category performance table

# 6. Test Data Browser
# Navigate to: http://localhost:5000/data-browser
# Try search: Search for "Laptop"
# Try filter: Select category, set dates
# Expected: Instant results, real-time updates

# 7. Test Analytics
# Navigate to: http://localhost:5000/analytics
# Click different chart buttons
# Expected: Charts update, stats cards change

# 8. Test Export
# Click Export dropdown
# Choose CSV or JSON
# Expected: File downloads automatically

# 9. Test Error Pages
# Navigate to: http://localhost:5000/nonexistent
# Expected: 404 error page
```

### API Testing

```bash
# Test API endpoints with curl

# Test filter API
curl -X POST http://localhost:5000/api/filter \
  -H "Content-Type: application/json" \
  -d '{"category": "Electronics", "status": "Completed"}'

# Test search API
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "Laptop", "type": "product"}'

# Test chart data API
curl http://localhost:5000/api/chart-data?type=category

# Test recommendations API
curl http://localhost:5000/api/recommendations

# Test data table API
curl http://localhost:5000/api/data-table?page=1
```

## 📝 Test Cases

### Test Suite 1: Data Cleaning
```
TC1.1: Upload file with duplicates
  - Verify duplicates are removed
  - Check cleaning report

TC1.2: Upload file with missing values
  - Verify missing values are filled
  - Check appropriate filling method

TC1.3: Upload file with bad data
  - Verify strings are cleaned
  - Verify data types are converted

TC1.4: Upload various file formats (only CSV should work)
  - CSV ✅ (should work)
  - TXT ❌ (should reject)
  - XLSX ❌ (should reject)
```

### Test Suite 2: Filtering
```
TC2.1: Filter by Category
  - Select "Electronics"
  - Verify only Electronics records shown
  - Check record count updated

TC2.2: Filter by Date Range
  - Select date range
  - Verify only matching dates shown

TC2.3: Filter by Status
  - Select "Completed"
  - Verify only completed orders shown

TC2.4: Combined Filters
  - Set category + date + status
  - Verify all filters applied correctly
  - Test reset button clears all

TC2.5: Filter with 0 results
  - Set filters with no matches
  - Verify "no records" message
```

### Test Suite 3: Search
```
TC3.1: Product Search
  - Search for "Laptop"
  - Verify matching products found
  - Verify highlighted in results

TC3.2: Customer Search
  - Search for "John"
  - Verify matching customers found
  - Check case-insensitive

TC3.3: Search with no results
  - Search for nonexistent item
  - Verify "no results" message

TC3.4: Empty search
  - Try to search with empty query
  - Verify error message
```

### Test Suite 4: Statistics
```
TC4.1: Quick Stats displayed
  - Check all 8 cards visible
  - Verify numbers are calculated correctly
  - Compare with manual calculations

TC4.2: Category Stats
  - Verify all categories listed
  - Check revenue calculations
  - Verify counts are accurate

TC4.3: Stats update after filtering
  - Apply filter
  - Stats should update accordingly
  - Test with multiple filters
```

### Test Suite 5: Visualizations
```
TC5.1: Charts render correctly
  - Category Revenue chart displays
  - Status Distribution chart displays
  - Top Products chart displays

TC5.2: Chart data accuracy
  - Verify chart values match stats
  - Check labels are correct
  - Verify colors are applied

TC5.3: Chart interactions
  - Hover tooltips appear
  - Click legend items (if applicable)
  - Responsive on different screen sizes

TC5.4: Analytics page charts
  - Switch between chart types
  - Verify data updates
  - Check statistics cards update
```

### Test Suite 6: Export
```
TC6.1: Export as CSV
  - Click export CSV
  - File downloads
  - Open file and verify structure
  - Check data integrity

TC6.2: Export as JSON
  - Click export JSON
  - File downloads
  - Parse JSON and verify
  - Check all fields present

TC6.3: Export filtered data
  - Apply filters
  - Export from filtered view
  - Verify only filtered rows exported

TC6.4: Export with special characters
  - Upload data with special chars
  - Export and verify encoding
  - Verify no data loss
```

### Test Suite 7: UI/UX
```
TC7.1: Navigation
  - All nav links work
  - Current page highlighted
  - Mobile hamburger menu works

TC7.2: Responsive Design
  - Test on desktop (1920x1080)
  - Test on tablet (768x1024)
  - Test on mobile (375x667)
  - All content visible and accessible

TC7.3: Notifications
  - Success message on upload
  - Error message on bad upload
  - Messages auto-dismiss appropriately

TC7.4: Loading States
  - Loading spinner shows during upload
  - Loading spinner shows during filter
  - Spinner disappears when complete
```

## 🚀 Deployment Guide

### Development Deployment

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run application
python app.py

# 3. Access at http://localhost:5000
```

### Production Deployment (Gunicorn)

```bash
# 1. Install production server
pip install gunicorn

# 2. Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# -w 4 = 4 worker processes
# -b 0.0.0.0:5000 = Bind to all interfaces on port 5000
```

### Production Deployment (Docker)

```dockerfile
# Create Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

```bash
# Build and run
docker build -t sales-tool .
docker run -p 5000:5000 sales-tool
```

### Production Settings

```python
# In app.py, change:
app.secret_key = 'your-secure-random-key-here'
app.run(debug=False)  # Disable debug mode

# Use environment variables:
import os
app.secret_key = os.environ.get('SECRET_KEY', 'fallback-key')
```

## 📊 Performance Testing

### Load Testing with Apache Bench

```bash
# Test 100 requests, 10 concurrent
ab -n 100 -c 10 http://localhost:5000/

# Expected: 
# - Requests per second: >100
# - Time per request: <100ms
# - Failed requests: 0
```

### Memory Usage

```bash
# Monitor during usage
python -m memory_profiler app.py

# Expected:
# - Initial: ~50MB
# - With data loaded: ~100MB
# - Peak usage: <200MB
```

## 🔍 Debug Mode

```python
# Enable console logging
import logging
logging.basicConfig(level=logging.DEBUG)

# In routes, add debug prints:
print(f"DEBUG: Received filter request: {data}")

# Use Flask debugger
app.config['PROPAGATE_EXCEPTIONS'] = True
```

## ✅ Final Checklist

Before considering complete:
- [ ] All modules import without errors
- [ ] Sample data uploads successfully
- [ ] Dashboard displays data and charts
- [ ] All 7 filtering combinations work
- [ ] Search works for products and customers
- [ ] Statistics calculate correctly
- [ ] Charts display with correct data
- [ ] Export produces valid CSV and JSON
- [ ] AI recommendations generate
- [ ] Responsive on mobile/tablet/desktop
- [ ] No errors in browser console
- [ ] No errors in Flask server logs
- [ ] All links navigate correctly
- [ ] Error pages display properly
- [ ] File size limits enforced
- [ ] Timestamp on exports

## 🐛 Debugging Tips

### Flask Not Starting
```bash
# Check if port is in use
lsof -i :5000  # Mac/Linux
netstat -ano | findstr :5000  # Windows
```

### Module Import Errors
```bash
# Verify installation
python -c "import pandas; print(pandas.__version__)"

# Reinstall if needed
pip install --upgrade pandas
```

### Charts Not Showing
```bash
# Check browser console (F12)
# Verify Chart.js CDN is accessible
# Clear cache and hard refresh (Ctrl+Shift+F5)
```

### Data Not Displaying
```bash
# Check server logs for errors
# Verify CSV format matches expectations
# Check file is not corrupted
# Try sample data first
```

## 📞 Support Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Chart.js Documentation: https://www.chartjs.org/docs/
- Bootstrap Documentation: https://getbootstrap.com/docs/

---

Happy testing! 🚀✨
