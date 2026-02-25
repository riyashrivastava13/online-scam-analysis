import pandas as pd

print("Starting preprocessing...")

input_file = "complaints.csv"
output_file = "complaints_small.csv"

try:
    chunks = pd.read_csv(input_file, chunksize=50000)
    print("File found. Reading in chunks...")

    filtered_data = []
    total_rows = 0

    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i+1} ...")

        # Show columns only once
        if i == 0:
            print("Columns in dataset:", list(chunk.columns))

        # Keep only useful columns if they exist
        cols = [col for col in ["Product", "Issue", "Date received", "Company"] if col in chunk.columns]
        chunk = chunk[cols]

        filtered_data.append(chunk.head(200))
        total_rows += len(chunk.head(200))

        if i >= 20:   # stop early (very important for large data)
            break

    df_small = pd.concat(filtered_data)
    df_small.to_csv(output_file, index=False)

    print("✅ Small dataset created:", output_file)
    print("Rows saved:", total_rows)

except Exception as e:
    print("❌ Error:", e)