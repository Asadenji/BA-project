import pandas as pd
from sklearn.preprocessing import LabelEncoder
 
def preprocess_data(df):
    df = df.copy()
    # Handle missing values
    df = df.dropna(subset=['DeliveryReliability', 'QualityDefectRate', 'AvgPrice'])
    # Encode categorical variable
    le = LabelEncoder()
    df['CategoryEncoded'] = le.fit_transform(df['Category'])
    return df
