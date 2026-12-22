"""Revisi data bersih. File lama hanya dibaca, tidak diubah."""
import pandas as pd

df = pd.read_csv("../Data_Hasil_Cleaning/06_data_bersih.csv", keep_default_na=False)
# di data mentah nilainya "None" (tidak minum alkohol), bukan tidak diketahui
df["alcohol_consumption"] = df["alcohol_consumption"].replace("Unknown", "None")
for kolom, batas in {"cholesterol_ldl": 1, "waist_circumference": 50}.items():
    salah = df[kolom] < batas
    print(kolom, "diperbaiki:", salah.sum())
    df.loc[salah, kolom] = int(df.loc[~salah, kolom].median())
df["kelompok_usia"] = pd.cut(df["age"], [0, 39, 49, 59, 69, 200],
                             labels=["<40", "40-49", "50-59", "60-69", "70+"])
df.to_csv("06_data_bersih_revisi.csv", index=False)
