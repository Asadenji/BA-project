import pandas as pd
from preprocessing import preprocess_data
from scoring import compute_scores, recommend
from visualization import plot_score_ranking, plot_delivery_vs_quality, plot_price_by_category
 
# Load dataset
df = pd.read_csv('supplier_data.csv')
 
# Preprocess data
df = preprocess_data(df)
 
# Compute scores and ranks
df = compute_scores(df)
 
# Generate category-level recommendations
recommendations = recommend(df)
print(recommendations)
 
# Visualizations
plot_score_ranking(df)
plot_delivery_vs_quality(df)
plot_price_by_category(df)
