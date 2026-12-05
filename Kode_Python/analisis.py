import os
import pandas as pd

# Membaca data hasil cleaning
df = pd.read_csv(
    "Data_Hasil_Cleaning/06_data_bersih.csv"
)

# Membuat folder untuk menyimpan hasil analisis
folder_output = "Hasil_Analisis"
os.makedirs(folder_output, exist_ok=True)

print("ANALISIS DATA HEART ATTACK PREDICTION INDONESIA")

# Pemetaan kolom berdasarkan perannya
pemetaan_kolom = pd.DataFrame({
    "Kategori": [
        "Waktu",
        "Angka",
        "Kategori",
        "Identitas",
        "Biner"
    ],
    "Kolom": [
        "Tidak tersedia",
        "age, cholesterol_level, waist_circumference, sleep_hours, blood_pressure_systolic, blood_pressure_diastolic, fasting_blood_sugar, cholesterol_hdl, cholesterol_ldl, triglycerides",
        "gender, region, income_level, smoking_status, alcohol_consumption, physical_activity, dietary_habits, air_pollution_exposure, stress_level, EKG_results",
        "Tidak tersedia",
        "hypertension, diabetes, obesity, family_history, previous_heart_disease, medication_usage, participated_in_free_screening, heart_attack"
    ]
})

pemetaan_kolom.to_csv(
    f"{folder_output}/01_pemetaan_kolom.csv",
    index=False
)

print("\nPemetaan kolom berhasil dibuat.")

# Menghitung KPI utama
total_responden = len(df)

jumlah_serangan = (
    df["heart_attack"] == 1
).sum()

persentase_serangan = (
    df["heart_attack"].mean() * 100
)

rata_rata_usia = df["age"].mean()

rata_rata_kolesterol = (
    df["cholesterol_level"].mean()
)

hasil_kpi = pd.DataFrame({
    "Indikator": [
        "Total responden",
        "Jumlah kasus serangan jantung",
        "Persentase serangan jantung",
        "Rata-rata usia",
        "Rata-rata kadar kolesterol"
    ],
    "Nilai": [
        total_responden,
        jumlah_serangan,
        round(persentase_serangan, 2),
        round(rata_rata_usia, 2),
        round(rata_rata_kolesterol, 2)
    ]
})

hasil_kpi.to_csv(
    f"{folder_output}/02_kpi_utama.csv",
    index=False
)

print("\nHasil KPI:")
print(hasil_kpi)

# Membuat ringkasan berdasarkan kelompok kategori
kolom_pengelompokan = [
    "gender",
    "region",
    "income_level"
]

for kolom in kolom_pengelompokan:

    hasil_grouping = (
        df.groupby(kolom, dropna=False)
        .agg(
            jumlah_responden=("heart_attack", "count"),
            jumlah_serangan=("heart_attack", "sum"),
            rata_rata_serangan=("heart_attack", "mean")
        )
        .reset_index()
    )

    hasil_grouping["persentase_serangan"] = (
        hasil_grouping["rata_rata_serangan"] * 100
    ).round(2)

    hasil_grouping = hasil_grouping.drop(
        columns=["rata_rata_serangan"]
    )

    hasil_grouping = hasil_grouping.sort_values(
        by="jumlah_serangan",
        ascending=False
    )

    hasil_grouping.to_csv(
        f"{folder_output}/03_grouping_{kolom}.csv",
        index=False
    )

    print(f"\nRingkasan berdasarkan {kolom}:")
    print(hasil_grouping)

# Membuat kolom turunan berupa kelompok usia
df["kelompok_usia"] = pd.cut(
    df["age"],
    bins=[0, 29, 39, 49, 59, float("inf")],
    labels=[
        "Di bawah 30",
        "30-39",
        "40-49",
        "50-59",
        "60 ke atas"
    ]
)

# Menghitung jumlah responden dan kasus berdasarkan usia
hasil_usia = (
    df.groupby("kelompok_usia", observed=False)
    .agg(
        jumlah_responden=("heart_attack", "count"),
        jumlah_serangan=("heart_attack", "sum"),
        rata_rata_serangan=("heart_attack", "mean")
    )
    .reset_index()
)

hasil_usia["persentase_serangan"] = (
    hasil_usia["rata_rata_serangan"] * 100
).round(2)

hasil_usia = hasil_usia.drop(
    columns=["rata_rata_serangan"]
)

hasil_usia.to_csv(
    f"{folder_output}/04_analisis_kelompok_usia.csv",
    index=False
)

print("\nAnalisis berdasarkan kelompok usia:")
print(hasil_usia)

# Menentukan kelompok usia dengan kasus tertinggi
peringkat_usia = hasil_usia.sort_values(
    by="jumlah_serangan",
    ascending=False
)

print("\nKelompok usia dengan jumlah kasus tertinggi:")
print(peringkat_usia.head(1))

# Membuat tabel silang gender dan wilayah
hasil_pivot = pd.pivot_table(
    df,
    index="gender",
    columns="region",
    values="heart_attack",
    aggfunc="mean"
)

# Mengubah nilai menjadi persentase
hasil_pivot = (hasil_pivot * 100).round(2)

hasil_pivot.to_csv(
    f"{folder_output}/05_tabel_silang_gender_region.csv"
)

print("\nTabel silang gender dan wilayah:")
print(hasil_pivot)

# Menghitung statistik deskriptif variabel numerik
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

hasil_numerik = df[kolom_numerik].describe().T

hasil_numerik.to_csv(
    f"{folder_output}/06_statistik_numerik.csv"
)

print("\nStatistik deskriptif:")
print(hasil_numerik)

print("\nANALISIS DATA SELESAI")
print("Seluruh hasil tersimpan di folder Hasil_Analisis.")
