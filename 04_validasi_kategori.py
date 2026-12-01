import pandas as pd
import os

# Membaca data hasil penanganan missing value
file_input = "Data_Hasil_Cleaning/03_penanganan_missing_value.csv"

df = pd.read_csv(file_input)

print("Jumlah baris dan kolom:", df.shape)

# Menentukan kolom kategorikal
kolom_kategori = [
    "gender",
    "region",
    "income_level",
    "smoking_status",
    "alcohol_consumption",
    "physical_activity",
    "dietary_habits",
    "air_pollution_exposure",
    "stress_level",
    "EKG_results"
]

# Memeriksa kategori yang tersedia pada setiap kolom
for kolom in kolom_kategori:
    if kolom in df.columns:
        print("\nKategori pada kolom", kolom, ":")
        print(df[kolom].value_counts(dropna=False))

# Memeriksa spasi berlebih pada data kategorikal
for kolom in kolom_kategori:
    if kolom in df.columns:
        df[kolom] = df[kolom].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

# Menyeragamkan format huruf pada data kategorikal
for kolom in kolom_kategori:
    if kolom in df.columns:
        df[kolom] = df[kolom].apply(
            lambda x: x.title() if isinstance(x, str) else x
        )

# Memeriksa kembali kategori setelah validasi
print("\nHasil validasi kategori:")

for kolom in kolom_kategori:
    if kolom in df.columns:
        print("\nKategori pada kolom", kolom, "setelah validasi:")
        print(df[kolom].value_counts(dropna=False))

# Membuat folder output jika belum tersedia
folder_output = "Data_Hasil_Cleaning"
os.makedirs(folder_output, exist_ok=True)

# Menyimpan hasil validasi kategori
file_output = os.path.join(
    folder_output,
    "04_validasi_kategori.csv"
)

df.to_csv(file_output, index=False)

print("\nData berhasil disimpan!")
print("Lokasi file:", file_output)

# Menampilkan kesimpulan hasil validasi
print("\nValidasi kategori selesai")
print("Jumlah baris:", len(df))
print("Jumlah kolom:", len(df.columns))
print("Jumlah kategori yang diperiksa:", len(kolom_kategori))