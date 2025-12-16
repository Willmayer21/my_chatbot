PANDAS CHEAT SHEET — Beginner → Functional
==========================================

0. CRITICAL BASICS (READ THIS FIRST)
------------------------------------


df["col"].to_list()
  df.state.to_list()

# state, x, y
# alaska, 32, 22

row = df[df["state"] == "alaska"]
x = row.x // x = row["x"]
y = row.y // y = row["y"]

x = 32
y = 22

*** --> numpy notations when printing x and y are normal and do not affect the numbers

---------------------------------------

add .str.lower() to change the result data inside the df:
eg: row = df[df.state.str.lower() == answer].iloc[0]

eg: answer in df.state.str.lower().values
.values get the value of the data
!!!!
.VALUES

-----------------------------------
------CREATE NEW FILE-----------
my_data = [1,2,3,4,5]
new_data = pandas.DataFrame(my_data)
new_data.to_csv("file_name.csv")

this create a new file in the folder we are in named file_name.csv

----------------------------------

# .iloc → select rows by POSITION (number)
df.iloc[0]          # first row
df.iloc[3]          # fourth row
df.iloc[0].col      # value from first row, "col" column

# .values → get the raw NumPy array inside a Series/DataFrame
df["col"].values    # array of all values in that column
"value" in df["col"].values    # membership check (YES/NO)

# Typical pattern for getting a single value:
df[df["state"] == "Ohio"].iloc[0].x
# 1. filter rows
# 2. take row 0
# 3. access the column

------------------------------------------------------------


1. LOAD DATA
------------
import pandas as pd

df = pd.read_csv("file.csv")
df = pd.read_excel("file.xlsx")

df.head()


2. SELECT COLUMNS
-----------------
Single column (Series):
df["col"]
df.col   # only if no spaces

Multiple columns (DataFrame):
df[["col1", "col2"]]


3. FILTER ROWS
--------------
df[df["col"] == "value"]
df[df["age"] > 30]
df[(df.age > 30) & (df.city == "Paris")]


4. CHECK IF A VALUE EXISTS
--------------------------
"value" in df["col"].values


5. BOOLEAN MASKS (IMPORTANT)
----------------------------
mask = df["col"] == "value"
df[mask]


6. MISSING DATA
---------------
df.isna()
df["col"].isna()
df["col"].notna()

Filter missing:
df[df["col"].isna()]


7. REPLACE / FILL MISSING
-------------------------
df["col"].fillna("Unknown", inplace=True)
df.fillna(0)


8. ADD / MODIFY COLUMNS
------------------------
df["new_col"] = df["a"] + df["b"]
df["upper"] = df["name"].str.upper()


9. DELETE COLUMNS
-----------------
df.drop("col", axis=1, inplace=True)


10. SORTING
-----------
df.sort_values("age")
df.sort_values(["age", "income"], ascending=[True, False])


11. GROUP BY (SUPER IMPORTANT)
------------------------------
df.groupby("col").mean()
df.groupby("col").count()
df.groupby("col")["age"].max()


12. UNIQUE VALUES
-----------------
df["col"].unique()
df["col"].nunique()
df["col"].value_counts()


13. SELECT ROWS BY INDEX
------------------------
df.loc[5]          # label index
df.iloc[5]         # position index
df.iloc[0:5]       # first 5 rows


14. EXPORT DATA
---------------
df.to_csv("out.csv", index=False)
df.to_excel("out.xlsx", index=False)


15. CONVERT TO PYTHON TYPES
---------------------------
df["col"].tolist()       # Python list
df["col"].to_numpy()     # NumPy array
df["col"].array          # Pandas internal array


16. QUICK DATA OVERVIEW
-----------------------
df.info()
df.describe()
df.shape
df.columns


COMMON GOTCHAS
---------------
1. "Nan" is NOT NaN → use .isna()
2. df.col fails if column name has spaces → use df["col"]
3. df["col"][0] gives a value, df["col"] gives a Series
4. Comparisons like df.col == value return a boolean array
5. Filtering returns a DataFrame → use .iloc[0] to get the row


END OF CHEAT SHEET
==================
