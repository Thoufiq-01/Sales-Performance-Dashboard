import pandas as pd
import matplotlib.pyplot as plt
import os

# Load YOUR CSV data (same as your original)
df = pd.read_csv('sales_data.csv')

# Clean data (same as your original)
df['Date'] = pd.to_datetime(df['Date'])
df['Revenue'] = df['Quantity'] * df['Unit_Price']
df['Profit'] = df['Revenue'] - df['Quantity'] * df['Cost'] - (df['Revenue'] * df['Discount'])
df['Profit_Margin'] = (df['Profit'] / df['Revenue']) * 100
df.dropna(inplace=True)
df['Month'] = df['Date'].dt.strftime('%Y-%m')  # Changed for plotting

# Insights (same as your original)
print("Monthly Revenue Trend:\n", df.groupby('Month')['Revenue'].sum())
print("\nRegion-wise Revenue:\n", df.groupby('Region')['Revenue'].sum().sort_values(ascending=False))
print("\nTop Products by Profit:\n", df.groupby('Product_Name')['Profit'].sum().sort_values(ascending=False))

print("\n🎨 Creating 4 PROFESSIONAL charts...")

# CHART 1: Monthly Revenue (your original + styled)
plt.figure(figsize=(12,6))
monthly_rev = df.groupby('Month')['Revenue'].sum()
monthly_rev.plot(kind='line', marker='o', linewidth=3, markersize=10, color='#FF6B6B')
plt.title('📈 Monthly Revenue Trend (Decline Feb-Mar)', fontweight='bold', fontsize=16)
plt.xlabel('Month')
plt.ylabel('Revenue ₹')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('CHART1_monthly_revenue.png', dpi=300, bbox_inches='tight')
plt.close()
print('✅ CHART1_monthly_revenue.png')

# CHART 2: Region Revenue Bar (your original + styled)
plt.figure(figsize=(10,6))
region_rev = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
colors = ['#4ECDC4','#FF9999','#99FF99','#FFCC99']
region_rev.plot(kind='bar', color=colors[:len(region_rev)], edgecolor='black', linewidth=1)
plt.title('🏛️ Region-wise Revenue (TS Leads)', fontweight='bold', fontsize=16)
plt.xlabel('Region')
plt.ylabel('Revenue ₹')
plt.xticks(rotation=0)
for i, v in enumerate(region_rev):
    plt.text(i, v + v*0.01, f'₹{v:,.0f}', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('CHART2_region_revenue.png', dpi=300, bbox_inches='tight')
plt.close()
print('✅ CHART2_region_revenue.png')

# CHART 3: Top Products Pie (NEW)
plt.figure(figsize=(10,8))
top_prods = df.groupby('Product_Name')['Profit'].sum().sort_values(ascending=False).head(6)
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57', '#FF9FF3']
top_prods.plot(kind='pie', autopct='%1.1f%%', colors=colors[:len(top_prods)], startangle=90, 
               textprops={'fontsize':12, 'weight':'bold'})
plt.title('🍎 Top Products by Profit Share', fontweight='bold', fontsize=16, pad=20)
plt.ylabel('')
plt.tight_layout()
plt.savefig('CHART3_top_products.png', dpi=300, bbox_inches='tight')
plt.close()
print('✅ CHART3_top_products.png')

# CHART 4: Revenue vs Profit Margin Scatter (NEW)
plt.figure(figsize=(12,7))
scatter = plt.scatter(df['Revenue'], df['Profit_Margin'], s=df['Quantity']*30, 
                     c=df['Quantity'], cmap='plasma', alpha=0.8, edgecolors='black', linewidth=0.5)
plt.colorbar(scatter, label='Order Quantity')
plt.title('💰 Revenue vs Profit Margin (Bubble = Quantity)', fontweight='bold', fontsize=16)
plt.xlabel('Revenue per Order ₹')
plt.ylabel('Profit Margin %')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('CHART4_revenue_profit.png', dpi=300, bbox_inches='tight')
plt.close()
print('✅ CHART4_revenue_profit.png')

# Export cleaned data (same as original)
df.to_csv('cleaned_sales.csv', index=False)
print("\n🎉 ALL 4 CHARTS + cleaned_sales.csv SAVED!")
print("Files:")
print("• CHART1_monthly_revenue.png")
print("• CHART2_region_revenue.png") 
print("• CHART3_top_products.png")
print("• CHART4_revenue_profit.png")
