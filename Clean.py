import pandas as pd

# 1. Read everything as text, so pandas doesn't guess
df = pd.read_csv("messy_sales.csv", dtype=str)
rows_read = len(df)

# 2. Remove rows where every cell is empty
df = df.dropna(how="all")
blank_rows = rows_read - len(df)

# 3. Tidy the text
df["Name"] = df["Name"].str.strip().str.title()
# TODO 1: do the same for City

# 4. Try each known date format until one fits
def clean_date(text):
    for pattern in ["%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d %b %Y"]:
        try:
            return pd.to_datetime(text, format=pattern).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return None

df["Date"] = df["Date"].apply(clean_date)

# 5. Keep only digits and the decimal point
df["Amount"] = df["Amount"].str.replace(r"[^0-9.-]", "", regex=True)
# TODO 2: turn Amount from text into numbers (look up pd.to_numeric)

# TODO 3: remove duplicates and count how many went
#         (look up drop_duplicates; copy the counting idea from step 2)

# TODO 4: add a "Needs review" column that is True when Amount is missing
#         (look up isna)

df.to_csv("clean_sales.csv", index=False)

# TODO 5: print rows read, blanks, duplicates, rows kept,
#         rows needing review, and the total amount