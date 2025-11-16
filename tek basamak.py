"""
import random

eleman= 0
dizi= []

while eleman<10:
    sayı = random.randint(1,100)
    if sayı %2 ==1:
        if sayı in dizi:

           dizi.remove(sayı)
        else:


            dizi.append(sayı)
            eleman +=1

print(dizi)
"""
import pandas as pd

import seaborn as sns

df =sns.load_dataset('titanic')
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.isna().sum())



for col in df.columns:
    print(col,df[col].unique())

dups= df.duplicated().sum()
print(f"Bulunan çift kayıtlar {dups}.")

df = df.drop_duplicates()
print(df.duplicated().sum())

if "pclass" in df.columns:
    df["pclass"] = df["pclass"].astype("category")
print(df["pclass"].dtypes)


silinecekler = ["fare"]
df = df.drop(columns=silinecekler)
print(df.columns)