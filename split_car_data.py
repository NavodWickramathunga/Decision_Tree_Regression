import pandas as pd
import os

# === File Paths ===
main_file = r"E:\OneDrive - Dialog Axiata PLC\Desktop\python\car_price_prediction_.csv"
save_path = r"E:\OneDrive - Dialog Axiata PLC\Desktop\python"

# === Read the main CSV ===
df = pd.read_csv(main_file)

# === Define column groups ===
columns_A = ["Car ID", "Brand", "Year"]
columns_B = ["Engine Size", "Fuel Type", "Transmission"]
columns_C = ["Mileage", "Condition"]
columns_D = ["Price", "Model"]

# === Create subsets (handle missing columns gracefully) ===
df_A = df[[col for col in columns_A if col in df.columns]]
df_B = df[[col for col in columns_B if col in df.columns]]
df_C = df[[col for col in columns_C if col in df.columns]]
df_D = df[[col for col in columns_D if col in df.columns]]

# === Save each subset as a separate CSV file ===
df_A.to_csv(os.path.join(save_path, "cars_sheet_A.csv"), index=False)
df_B.to_csv(os.path.join(save_path, "cars_sheet_B.csv"), index=False)
df_C.to_csv(os.path.join(save_path, "cars_sheet_C.csv"), index=False)
df_D.to_csv(os.path.join(save_path, "cars_sheet_D.csv"), index=False)

print("✅ CSV files created successfully and saved in:")
print(save_path)
