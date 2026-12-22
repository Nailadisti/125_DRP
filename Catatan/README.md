# Revisi data

`perbaikan.py` membaca `Data_Hasil_Cleaning/06_data_bersih.csv` (tidak diubah) dan menghasilkan `06_data_bersih_revisi.csv`.

- alkohol "Unknown" menjadi "None" (94.848 baris)
- LDL di bawah 1 diganti median (20 baris)
- lingkar pinggang di bawah 50 cm diganti median (493 baris)
- kolom baru `kelompok_usia`
