import time
import numpy as np
import pandas as pd

# 1. Load and inspect
df = pd.read_csv("titanic.csv")
print(df.head())
print(df.shape)
print(df.isnull().sum())

# 2. Clean: duplicates, missing values, data types
df = df.drop_duplicates()
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df = df.drop(columns=["Cabin"])
df["Age"] = df["Age"].astype(int)
print(df.isnull().sum())

# 3. Filter, sort, group
print(df[df["Age"] > 30].head())
print(df.sort_values("Fare", ascending=False).head())
print(df.groupby("Sex")["Survived"].mean())

# 4. NumPy vs loop
fares = np.tile(df["Fare"].to_numpy(), 2000)
start = time.time()
loop = [f * 1.10 for f in fares]
print("Loop time  :", round(time.time() - start, 4))
start = time.time()
vec = fares * 1.10
print("NumPy time :", round(time.time() - start, 4))