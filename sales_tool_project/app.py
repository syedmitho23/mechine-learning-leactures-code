"""
Flask Sales Tool Application
Features:
- Dynamic filtering (Category & Date Range)
- Data upload and cleaning
- AI recommendations
- Statistical summaries
- Search functionality
- Data export
- Interactive visualizations
"""

from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
from werkzeug.utils import secure_filename
import pandas as pd
import os
from datetime import datetime
import json

# Import custom modules
from data_sanitizer import clean_sales_data
from recommendation_engine import get_ai_recommendations
from utilities import StatisticsGenerator, SearchAndFilter, DataExporter

app = Flask(__name__)
app.secret_key = 'sales-tool-secret-key'

# Configuration
ALLOWED_EXTENSIONS = {'csv'}
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Global data storage
current_data = None
original_data = None
cleaning_report = None


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('dashboard.html')
def dashboard():
    """Main dashboard page"""
    global current_data
    
    if current_data is None:
        return redirect(url_for('upload'))
    
    # Generate statistics
    stats = StatisticsGenerator.generate_quick_stats(current_data)
    category_stats = StatisticsGenerator.generate_category_stats(current_data)
    
    # Get recommendations
    recommendations = get_ai_recommendations(current_data)
    
    return render_template('dashboard.html', 
                         stats=stats,
                         category_stats=category_stats,
                         recommendations=recommendations)


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Upload CSV file"""
    global current_data, original_data, cleaning_report
    
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if not allowed_file(file.filename):
            flash('Only CSV files allowed', 'error')
            return redirect(request.url)
        
        try:
            # Save uploaded file
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Clean data
            flash('Cleaning data...', 'info')
            df_clean, report = clean_sales_data(filepath)
            
            current_data = df_clean
            original_data = df_clean.copy()
            cleaning_report = report
            
            flash(f'File uploaded successfully! {report.get("duplicates_removed", 0)} duplicates removed, {report.get("missing_values_filled", 0)} missing values filled', 'success')
            return redirect(url_for('dashboard'))
        
        except Exception as e:
            flash(f'Error processing file: {str(e)}', 'error')
            return redirect(request.url)
    
    return render_template('upload.html')


@app.route('/api/filter', methods=['POST'])
def filter_data():
    """API endpoint for filtering"""
    global current_data, original_data
    
    if current_data is None:
        return jsonify({'error': 'No data loaded'}), 400
    
    data = request.get_json()
    filters = {
        'category': data.get('category'),
        'start_date': data.get('start_date'),
        'end_date': data.get('end_date'),
        'status': data.get('status')
    }
    
    # Reset to original data
    filtered_df = original_data.copy()
    
    # Apply filters
    filtered_df = SearchAndFilter.combined_filter(filtered_df, filters)
    
    # Generate stats for filtered data
    stats = StatisticsGenerator.generate_quick_stats(filtered_df)
    category_stats = StatisticsGenerator.generate_category_stats(filtered_df)
    
    return jsonify({
        'success': True,
        'record_count': len(filtered_df),
        'stats': stats,
        'category_stats': category_stats,
        'data': filtered_df.to_dict('records') if len(filtered_df) <= 100 else filtered_df.head(100).to_dict('records')
    })


@app.route('/api/search', methods=['POST'])
def search_data():
    """API endpoint for search"""
    global current_data
    
    if current_data is None:
        return jsonify({'error': 'No data loaded'}), 400
    
    query = request.get_json().get('query', '')
    search_type = request.get_json().get('type', 'product')
    
    if search_type == 'product':
        results = SearchAndFilter.search_products(current_data, query)
    elif search_type == 'customer':
        results = SearchAndFilter.search_customers(current_data, query)
    else:
        results = pd.DataFrame()
    
    return jsonify({
        'success': True,
        'record_count': len(results),
        'results': results.to_dict('records')
    })


@app.route('/api/data-table')
def get_data_table():
    """Get current data for table display"""
    global current_data
    
    if current_data is None:
        return jsonify({'error': 'No data loaded'}), 400
    
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    start = (page - 1) * per_page
    end = start + per_page
    
    data = current_data.iloc[start:end]
    
    return jsonify({
        'success': True,
        'page': page,
        'per_page': per_page,
        'total': len(current_data),
        'data': data.to_dict('records')
    })


@app.route('/export/<format>')
def export_data(format):
    """Export data"""
    global current_data
    
    if current_data is None:
        flash('No data to export', 'error')
        return redirect(url_for('dashboard'))
    
    try:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        if format == 'csv':
            filename = f'sales_data_{timestamp}.csv'
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            DataExporter.export_to_csv(current_data, filepath)
        
        elif format == 'json':
            filename = f'sales_data_{timestamp}.json'
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            DataExporter.export_to_json(current_data, filepath)
        
        else:
            flash('Invalid format', 'error')
            return redirect(url_for('dashboard'))
        
        return send_file(filepath, as_attachment=True, download_name=filename)
    
    except Exception as e:
        flash(f'Export failed: {str(e)}', 'error')
        return redirect(url_for('dashboard'))


@app.route('/api/recommendations')
def get_recommendations():
    """Get AI recommendations"""
    global current_data
    
    if current_data is None:
        return jsonify({'error': 'No data loaded'}), 400
    
    recommendations = get_ai_recommendations(current_data)
    return jsonify(recommendations)


@app.route('/api/chart-data')
def chart_data():
    """Get data for charts"""
    global current_data
    
    if current_data is None:
        return jsonify({'error': 'No data loaded'}), 400
    
    chart_type = request.args.get('type', 'category')
    
    if chart_type == 'category':
        data = current_data.groupby('Category')['Price'].sum().to_dict()
        labels = list(data.keys())
        values = list(data.values())
    
    elif chart_type == 'status':
        if 'Status' in current_data.columns:
            data = current_data['Status'].value_counts().to_dict()
        else:
            data = {}
        labels = list(data.keys())
        values = list(data.values())
    
    elif chart_type == 'product':
        data = current_data.groupby('Product')['Quantity'].sum().nlargest(10).to_dict()
        labels = list(data.keys())
        values = list(data.values())
    
    else:
        return jsonify({'error': 'Invalid chart type'}), 400
    
    return jsonify({
        'labels': labels,
        'values': values,
        'chart_type': chart_type
    })


@app.route('/analytics')
def analytics():
    """Analytics page"""
    global current_data
    
    if current_data is None:
        return redirect(url_for('upload'))
    
    return render_template('analytics.html')


@app.route('/data-browser')
def data_browser():
    """Data browser page"""
    global current_data
    
    if current_data is None:
        return redirect(url_for('upload'))
    
    categories = sorted(current_data['Category'].unique().tolist()) if 'Category' in current_data.columns else []
    statuses = sorted(current_data['Status'].unique().tolist()) if 'Status' in current_data.columns else []
    
    return render_template('data_browser.html', 
                         categories=categories,
                         statuses=statuses)


@app.errorhandler(404)
def not_found(e):
    """404 error handler"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    """500 error handler"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
