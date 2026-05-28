from extract import extract_data
from transform import transform_data
from load import load_data

# EXTRACT STAGE
df = extract_data()

print("RAW DATA")
print(df)

# TRANSFORM STAGE
processed_df = transform_data(df)

print("\nPROCESSED DATA")
print(processed_df)

# LOAD STAGE
load_data(processed_df)

print("\nETL PIPELINE COMPLETED")