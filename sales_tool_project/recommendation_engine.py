"""
AI Recommendation Engine - Provides intelligent business insights
"""

import pandas as pd
from datetime import datetime, timedelta


class RecommendationEngine:
    """Generates AI-powered recommendations for sales data"""
    
    def __init__(self, cleaned_df):
        """Initialize with cleaned data"""
        self.df = cleaned_df
        self.recommendations = []
    
    def analyze_category_performance(self):
        """Analyze which categories are performing"""
        if 'Category' not in self.df.columns:
            return self
        
        category_stats = self.df.groupby('Category').agg({
            'Price': 'sum',
            'Quantity': 'sum',
            'Transaction_ID': 'count'
        }).rename(columns={'Transaction_ID': 'Orders'})
        
        top_category = category_stats['Price'].idxmax()
        revenue = category_stats['Price'].max()
        
        recommendation = f"🎯 HIGH PRIORITY: Focus on '{top_category}' category - Generated ${revenue:.2f} in revenue. Recommend: Increase inventory and marketing for this category."
        self.recommendations.append(recommendation)
        return self
    
    def analyze_sales_trends(self):
        """Analyze sales trends over time"""
        if 'Date' not in self.df.columns:
            return self
        
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        recent_sales = self.df[self.df['Date'] >= self.df['Date'].max() - timedelta(days=10)]
        
        completion_rate = (recent_sales['Status'] == 'Completed').sum() / len(recent_sales) * 100
        
        if completion_rate >= 80:
            recommendation = f"✅ GROWTH OPPORTUNITY: {completion_rate:.1f}% order completion rate (last 10 days). Recommend: Maintain current fulfillment process and scale operations."
        else:
            recommendation = f"⚠️ ACTION NEEDED: Only {completion_rate:.1f}% completion rate. Recommend: Review pending orders and improve fulfillment."
        
        self.recommendations.append(recommendation)
        return self
    
    def analyze_customer_segments(self):
        """Analyze customer age segments"""
        if 'Customer_Age' not in self.df.columns:
            return self
        
        age_groups = pd.cut(self.df['Customer_Age'], bins=[0, 30, 45, 60, 150], 
                            labels=['Young (18-30)', 'Mid (31-45)', 'Mature (46-60)', 'Senior (60+)'])
        
        segment_revenue = self.df.groupby(age_groups)['Price'].sum()
        top_segment = segment_revenue.idxmax()
        top_revenue = segment_revenue.max()
        
        recommendation = f"👥 TARGET DEMOGRAPHIC: '{top_segment}' customers are top spenders (${top_revenue:.2f}). Recommend: Create targeted marketing campaigns and personalized offers for this segment."
        self.recommendations.append(recommendation)
        return self
    
    def product_recommendations(self):
        """Recommend products to promote"""
        if 'Product' not in self.df.columns:
            return self
        
        product_stats = self.df.groupby('Product').agg({
            'Quantity': 'sum',
            'Price': 'mean'
        }).sort_values('Quantity', ascending=False)
        
        if len(product_stats) > 0:
            top_product = product_stats.index[0]
            quantity_sold = product_stats['Quantity'].iloc[0]
            
            recommendation = f"📦 BEST SELLER: '{top_product}' is your top product with {int(quantity_sold)} units sold. Recommend: Bundle this product with complementary items to increase average order value."
            self.recommendations.append(recommendation)
        
        return self
    
    def inventory_alert(self):
        """Alert about inventory issues"""
        low_quantity_products = self.df[self.df['Quantity'] < 3]['Product'].unique()
        
        if len(low_quantity_products) > 0:
            products_list = ', '.join(low_quantity_products[:3])
            recommendation = f"📉 INVENTORY ALERT: Low stock detected for: {products_list}. Recommend: Reorder these products immediately to avoid stockouts."
            self.recommendations.append(recommendation)
        
        return self
    
    def get_recommendations(self):
        """Get all generated recommendations"""
        return self.recommendations
    
    def generate_action_summary(self):
        """Generate executive summary"""
        summary = {
            'total_recommendations': len(self.recommendations),
            'recommendations': self.recommendations,
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        return summary


def get_ai_recommendations(cleaned_df):
    """
    Generate AI recommendations for the dataset
    
    Args:
        cleaned_df: Cleaned pandas DataFrame
    
    Returns:
        Dictionary with recommendations and summary
    """
    engine = RecommendationEngine(cleaned_df)
    
    # Run all analyses
    engine.analyze_category_performance() \
          .analyze_sales_trends() \
          .analyze_customer_segments() \
          .product_recommendations() \
          .inventory_alert()
    
    return engine.generate_action_summary()


if __name__ == "__main__":
    # Test with sample data
    from data_sanitizer import clean_sales_data
    
    df_clean, _ = clean_sales_data("sales_data.csv")
    
    recommendations = get_ai_recommendations(df_clean)
    
    print("\n" + "="*60)
    print("AI RECOMMENDATION ENGINE - BUSINESS INSIGHTS")
    print("="*60)
    print(f"\nGenerated: {recommendations['generated_at']}")
    print(f"Total Recommendations: {recommendations['total_recommendations']}\n")
    
    for i, rec in enumerate(recommendations['recommendations'], 1):
        print(f"{i}. {rec}\n")
