import pandas as pd

# 1. Read everything as text, so pandas doesn't guess
df = pd.read_csv("messy_sales.csv", dtype=str)
rows_read = len(df)

# 2. Remove rows where every cell is empty
df = df.dropna(how="all")
blank_rows = rows_read - len(df)

# 3. Tidy the text
df["Name"] = df["Name"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

# 4. Try each known date format until one fits
def clean_date(text):
    for pattern in ["%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d %b %Y"]:
        try:
            return pd.to_datetime(text, format=pattern).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return None

df["Date"] = df["Date"].str.strip().apply(clean_date)

# 5. Keep only digits, the decimal point and the minus sign
df["Amount"] = df["Amount"].str.replace(r"[^0-9.-]", "", regex=True)
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# 6. Remove duplicates, now that matching rows look the same
before = len(df)
df = df.drop_duplicates()
duplicates = before - len(df)

# 7. Flag rows with a missing amount or an unreadable date
df["Needs review"] = df["Amount"].isna() | df["Date"].isna()

# 8. Save and report
df.to_csv("clean_sales.csv", index=False)
print("Rows read:", rows_read)
print("Blank rows removed:", blank_rows)
print("Duplicates removed:", duplicates)
print("Rows kept:", len(df))
print("Rows needing review:", df["Needs review"].sum())
print(f"Total amount: {df['Amount'].sum():.2f}")