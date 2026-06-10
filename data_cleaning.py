
import pandas as pd

def clean_data(path):
    df=pd.read_csv(path)
    df=df.drop_duplicates()
    for c in df.select_dtypes(include='number').columns:
        df[c]=df[c].fillna(df[c].median())
    return df
