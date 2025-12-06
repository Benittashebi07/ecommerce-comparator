import pandas as pd

# Assume 'df_processed' is the DataFrame you want to save
# For example, let's load your original data first:
df = pd.read_csv("flipkart_amazon_large_dataset.csv")

# --- Perform some processing (example: getting average rating by platform) ---
df_summary = df.groupby('Platform')['Rating'].mean().reset_index()

# --- Saving the new summary CSV file into a folder named 'data' ---

# NOTE: The path is 'folder_name/file_name.csv'
df_summary.to_csv('data/platform_summary.csv', index=False)

print("Saved processed data to data/platform_summary.csv")