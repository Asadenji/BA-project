import matplotlib.pyplot as plt
import seaborn as sns
 
def plot_score_ranking(df, top_n=12):
    top = df.sort_values('CompositeScore', ascending=False).head(top_n)
    plt.bar(top['SupplierID'], top['CompositeScore'])
    plt.title('Composite Performance Score - Top Suppliers')
    plt.xticks(rotation=45, ha='right')
    plt.show()
 
def plot_delivery_vs_quality(df):
    plt.scatter(df['DeliveryReliability'], df['QualityDefectRate'], c=df['CompositeScore'], cmap='RdYlGn')
    plt.title('Delivery Reliability vs Quality Defect Rate')
    plt.xlabel('Delivery Reliability (%)')
    plt.ylabel('Quality Defect Rate (%)')
    plt.colorbar(label='Composite Score')
    plt.show()
 
def plot_price_by_category(df):
    sns.boxplot(data=df, x='Category', y='AvgPrice')
    plt.title('Average Price Distribution by Category')
    plt.xticks(rotation=20, ha='right')
    plt.show()
