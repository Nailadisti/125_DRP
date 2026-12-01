import pandas as pd

# Membaca data hasil validasi numerik
df = pd.read_csv(
    "Data_Hasil_Cleaning/05_validasi_numerik.csv"
)

print("==========================================")
print("       VALIDASI DATASET HEART ATTACK")
print("==========================================")

# Memeriksa ukuran dataset
print("\nRingkasan dataset")

print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])
print("Ukuran dataset:", df.shape)

# Memeriksa tipe data
print("\nInformasi tipe data")

df.info()

print("\nJumlah masing-masing tipe data:")
print(df.dtypes.value_counts())

# Memeriksa missing values
print("\nPemeriksaan missing values")

tabel_missing = pd.DataFrame({
    "Jumlah Kosong": df.isna().sum(),
    "Persentase (%)": (
        df.isna().mean() * 100
    ).round(2)
})

print(
    tabel_missing[
        tabel_missing["Jumlah Kosong"] > 0
    ]
)

print(
    "\nTotal seluruh data kosong:",
    df.isna().sum().sum()
)

# Memeriksa data duplikat
print("\nPemeriksaan data duplikat")

print(
    "Jumlah baris duplikat:",
    df.duplicated().sum()
)

# Memeriksa variabel kategorik
print("\nPemeriksaan variabel kategorik")

kolom_kategorik = df.select_dtypes(
    include=["object"]
).columns

for kolom in kolom_kategorik:

    print(f"\nVariabel: {kolom}")

    print("Jumlah kategori unik:",
          df[kolom].nunique())

    print(
        df[kolom].value_counts(
            dropna=False
        ).head(10)
    )

    jumlah_spasi = (
        df[kolom].dropna().astype(str) !=
        df[kolom].dropna().astype(str).str.strip()
    ).sum()

    print(
        "Jumlah data dengan spasi berlebih:",
        jumlah_spasi
    )

# Memeriksa statistik deskriptif variabel numerik
print("\nStatistik deskriptif")

kolom_numerik = df.select_dtypes(
    include=["number"]
).columns

print(
    df[kolom_numerik].describe().T
)

# Memeriksa variabel kesehatan biner
print("\nPemeriksaan variabel biner")

kolom_biner = [
    "hypertension",
    "diabetes",
    "obesity",
    "family_history",
    "previous_heart_disease",
    "medication_usage",
    "participated_in_free_screening",
    "heart_attack"
]

for kolom in kolom_biner:

    if kolom in df.columns:

        print(f"\n{kolom}:")

        print(
            df[kolom].value_counts(
                dropna=False
            )
        )

        nilai_tidak_valid = (
            df[kolom].notna() &
            ~df[kolom].isin([0, 1])
        ).sum()

        print(
            "Jumlah nilai di luar 0 dan 1:",
            nilai_tidak_valid
        )

# Memeriksa nilai negatif
print("\nPemeriksaan nilai negatif")

for kolom in kolom_numerik:

    jumlah_negatif = (
        df[kolom] < 0
    ).sum()

    print(
        f"{kolom}: {jumlah_negatif}"
    )

# Memeriksa rentang variabel kesehatan
print("\nPemeriksaan data kesehatan")

kolom_kesehatan = [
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

for kolom in kolom_kesehatan:

    if kolom in df.columns:

        print(f"\nVariabel: {kolom}")
        print("Minimum :", df[kolom].min())
        print("Median  :", df[kolom].median())
        print("Maksimum:", df[kolom].max())

# Mendeteksi outlier menggunakan metode IQR
print("\nPemeriksaan outlier")

for kolom in kolom_kesehatan:

    if kolom in df.columns:

        q1 = df[kolom].quantile(0.25)
        q3 = df[kolom].quantile(0.75)

        iqr = q3 - q1

        batas_bawah = q1 - (1.5 * iqr)
        batas_atas = q3 + (1.5 * iqr)

        jumlah_outlier = (
            (df[kolom] < batas_bawah) |
            (df[kolom] > batas_atas)
        ).sum()

        print(
            f"{kolom}: {jumlah_outlier}"
        )

# Memeriksa kesesuaian tekanan darah
print("\nPemeriksaan tekanan darah")

if (
    "blood_pressure_systolic" in df.columns
    and "blood_pressure_diastolic" in df.columns
):

    jumlah_tidak_sesuai = (
        df["blood_pressure_systolic"] <
        df["blood_pressure_diastolic"]
    ).sum()

    print(
        "Jumlah sistolik lebih kecil dari diastolik:",
        jumlah_tidak_sesuai
    )

# Memeriksa distribusi target heart_attack
print("\nDistribusi target heart_attack")

jumlah_target = df["heart_attack"].value_counts(
    dropna=False
)

persentase_target = (
    df["heart_attack"].value_counts(
        normalize=True,
        dropna=False
    ) * 100
).round(2)

tabel_target = pd.DataFrame({
    "Jumlah Data": jumlah_target,
    "Persentase (%)": persentase_target
})

print(tabel_target)

# Menampilkan ringkasan hasil validasi
print("\nRingkasan hasil validasi")

print("Jumlah baris akhir:", len(df))
print("Jumlah kolom akhir:", len(df.columns))
print("Jumlah missing values:", df.isna().sum().sum())
print("Jumlah data duplikat:", df.duplicated().sum())

# Menyimpan data hasil cleaning
df.to_csv(
    "Data_Hasil_Cleaning/06_data_bersih.csv",
    index=False
)

print("\n==========================================")
print("          VALIDASI DATA SELESAI")
print("==========================================")

print("File berhasil disimpan:")
print("Data_Hasil_Cleaning/06_data_bersih.csv")