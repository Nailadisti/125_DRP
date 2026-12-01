import pandas as pd

# Membaca data hasil validasi kategori
file_input = "Data_Hasil_Cleaning/04_validasi_kategori.csv"

df = pd.read_csv(file_input)

print("Jumlah baris dan kolom:", df.shape)

# Menentukan kolom numerik yang akan diperiksa
kolom_numerik = [
    "age",
    "cholesterol_level",
    "waist_circumference",
    "sleep_hours",
    "blood_pressure_systolic",
    "blood_pressure_diastolic",
    "fasting_blood_sugar",
    "cholesterol_hdl",
    "cholesterol_ldl",
    "triglycerides"
]

# Memeriksa tipe data setiap kolom numerik
print("\nTipe data kolom numerik:")

for kolom in kolom_numerik:
    if kolom in df.columns:
        print(kolom, ":", df[kolom].dtype)

# Memeriksa missing value pada kolom numerik
print("\nJumlah missing value:")

for kolom in kolom_numerik:
    if kolom in df.columns:
        print(kolom, ":", df[kolom].isnull().sum())

# Memeriksa nilai negatif pada kolom numerik
print("\nJumlah nilai negatif:")

for kolom in kolom_numerik:
    if kolom in df.columns:
        jumlah_negatif = (df[kolom] < 0).sum()
        print(kolom, ":", jumlah_negatif)

# Menampilkan statistik deskriptif
print("\nStatistik deskriptif data numerik:")

kolom_tersedia = [
    kolom for kolom in kolom_numerik
    if kolom in df.columns
]

print(df[kolom_tersedia].describe())

# Mendeteksi outlier menggunakan metode IQR
print("\nJumlah outlier pada setiap kolom:")

for kolom in kolom_tersedia:
    q1 = df[kolom].quantile(0.25)
    q3 = df[kolom].quantile(0.75)

    iqr = q3 - q1

    batas_bawah = q1 - (1.5 * iqr)
    batas_atas = q3 + (1.5 * iqr)

    jumlah_outlier = (
        (df[kolom] < batas_bawah) |
        (df[kolom] > batas_atas)
    ).sum()

    print(kolom, ":", jumlah_outlier)

# Menampilkan nilai minimum, maksimum, dan rata-rata
print("\nRingkasan nilai numerik:")

for kolom in kolom_tersedia:
    print("\nKolom:", kolom)
    print("Nilai minimum:", df[kolom].min())
    print("Nilai maksimum:", df[kolom].max())
    print("Nilai rata-rata:", df[kolom].mean())

# Menyimpan hasil validasi numerik
file_output = "Data_Hasil_Cleaning/05_validasi_numerik.csv"

df.to_csv(file_output, index=False)

print("\nData berhasil disimpan!")
print("Lokasi file:", file_output)

# Menampilkan kesimpulan hasil validasi
print("\nValidasi numerik selesai")
print("Jumlah baris:", len(df))
print("Jumlah kolom:", len(df.columns))