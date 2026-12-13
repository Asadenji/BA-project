import pandas as pd
 
WEIGHTS = {'delivery': 0.40, 'quality': 0.35, 'price': 0.25}
 
def normalize(series, invert=False):
    n = (series - series.min()) / (series.max() - series.min())
    return 1 - n if invert else n
 
def compute_scores(df):
    df = df.copy()
    df['Norm_Delivery'] = normalize(df['DeliveryReliability'])
    df['Norm_Quality']  = normalize(df['QualityDefectRate'], invert=True)
    df['Norm_Price']    = normalize(df['AvgPrice'], invert=True)
 
    df['CompositeScore'] = (
        WEIGHTS['delivery'] * df['Norm_Delivery'] +
        WEIGHTS['quality']  * df['Norm_Quality'] +
        WEIGHTS['price']    * df['Norm_Price']
    ) * 100
 
    df['Rank'] = df['CompositeScore'].rank(ascending=False, method='min').astype(int)
    return df.sort_values('Rank')
 
def recommend(df):
    recs = {}
    for category, g in df.groupby('Category'):
        high_performers = (g['CompositeScore'] >= 70).sum()
        top_share = g.sort_values('CompositeScore', ascending=False)['OrderVolume'].iloc[0] / g['OrderVolume'].sum()
        if high_performers >= 3:
            recs[category] = 'Consolidate (retain top 2 suppliers)'
        elif top_share > 0.55 or high_performers <= 1:
            recs[category] = 'Diversify (reduce single-source risk)'
        else:
            recs[category] = 'Maintain current base'
    return recs
