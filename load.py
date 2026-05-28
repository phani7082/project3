def load_data(df):

    df.to_csv("processed_sales.csv", index=False)

    print("Processed file saved successfully")