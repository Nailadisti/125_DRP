import pandas as pd
import os

# Membaca data hasil standarisasi teks
file_input = "Data_Hasil_Cleaning/02_standarisasi_teks.csv"

df = pd.read_csv(file_input)

print("Jumlah baris dan kolom:", df.shape)

# Memeriksa missing value sebelum penanganan
print("\nJumlah missing value sebelum penanganan:")

missing_awal = df.isnull().sum()
print(missing_awal)

print("\nTotal missing value:", missing_awal.sum())

# Mengubah teks kosong atau hanya berisi spasi menjadi NaN
kolom_teks = df.select_dtypes(include="object").columns

for kolom in kolom_teks:
    df[kolom] = df[kolom].replace(r"^\s*$", pd.NA, regex=True)


# Menangani missing value pada kolom alcohol_consumption
# Data kosong diganti dengan kategori Unknown karena nilainya tidak diketahui
if "alcohol_consumption" in df.columns:
    jumlah_kosong = df["alcohol_consumption"].isnull().sum()

    df["alcohol_consumption"] = (
        df["alcohol_consumption"].fillna("Unknown")
    )

    print(
        "\nMissing value pada alcohol_consumption yang ditangani:",
        jumlah_kosong
    )
else:
    print("\nKolom alcohol_consumption tidak ditemukan!")

# Memeriksa missing value setelah penanganan
print("\nJumlah missing value setelah penanganan:")

missing_akhir = df.isnull().sum()
print(missing_akhir)

print("\nTotal missing value setelah penanganan:",
      missing_akhir.sum())

# Membuat folder output jika belum tersedia
folder_output = "Data_Hasil_Cleaning"
os.makedirs(folder_output, exist_ok=True)

# Menyimpan hasil penanganan missing value
file_output = os.path.join(
    folder_output,
    "03_penanganan_missing_value.csv"
)

df.to_csv(file_output, index=False)

print("\nData berhasil disimpan!")
print("Lokasi file:", file_output)

# Menampilkan kesimpulan hasil penanganan
print("\nPenanganan missing value selesai")
print("Jumlah baris:", len(df))
print("Jumlah kolom:", len(df.columns))
print("Total missing value:", df.isnull().sum().sum())