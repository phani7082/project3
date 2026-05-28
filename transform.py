def transform_data(df):

    # REMOVE NULL VALUES
    df = df.dropna()

    # REMOVE DUPLICATES
    df = df.drop_duplicates()

    # ADD TAX COLUMN
    df["tax"] = df["sales"] * 0.05

    return df

