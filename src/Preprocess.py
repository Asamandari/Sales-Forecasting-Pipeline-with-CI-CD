def clean_data(df):
    df = df.dropna()
    df["sales"] = df["sales"].astype(float)
    return df
