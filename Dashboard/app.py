from pathlib import Path
import pandas as pd, plotly.express as px, streamlit as st

st.set_page_config(page_title="Dashboard Serangan Jantung", page_icon="❤️", layout="wide")

@st.cache_data
def muat():
    return pd.read_csv(Path(__file__).parent / "data" / "06_data_bersih_revisi.csv", keep_default_na=False)

df = muat()
st.title("Dashboard Risiko Serangan Jantung di Indonesia")

st.sidebar.header("Filter")
f = df
for kolom, label in [("region", "Wilayah"), ("gender", "Jenis kelamin"),
                     ("income_level", "Pendapatan"), ("smoking_status", "Status merokok")]:
    opsi = sorted(df[kolom].unique())
    f = f[f[kolom].isin(st.sidebar.multiselect(label, opsi, default=opsi))]
a, b = int(df.age.min()), int(df.age.max())
f = f[f.age.between(*st.sidebar.slider("Rentang usia", a, b, (a, b)))]
if f.empty:
    st.warning("Tidak ada data untuk filter ini.")
    st.stop()

k = st.columns(5)
k[0].metric("Jumlah pasien", f"{len(f):,}")
k[1].metric("Serangan jantung", f"{f.heart_attack.mean():.1%}")
k[2].metric("Rata-rata usia", f"{f.age.mean():.1f} th")
k[3].metric("Hipertensi", f"{f.hypertension.mean():.1%}")
k[4].metric("Diabetes", f"{f.diabetes.mean():.1%}")

def grafik(judul, baris, acuan, urutan=None, warna=None):
    st.subheader(judul)
    grup = [baris] + ([warna] if warna else [])
    p = f.groupby(grup)["heart_attack"].agg(["mean", "count"]).reset_index()
    p["persen"] = (p["mean"] * 100).round(1)
    fig = px.bar(p, x=baris, y="persen", color=warna, barmode="group", text="persen",
                 category_orders={baris: urutan} if urutan else None,
                 labels={"persen": "Serangan jantung (%)"}, height=360)
    st.plotly_chart(fig, width="stretch")
    st.info("Acuan: " + acuan)
    with st.expander("Tabel pivot"):
        st.dataframe(p[grup + ["count", "persen"]], hide_index=True)

def ya_tidak(kolom):
    return f[kolom].map({0: "Tidak", 1: "Ya"})

f = f.assign(Hipertensi=ya_tidak("hypertension"), Diabetes=ya_tidak("diabetes"),
             Obesitas=ya_tidak("obesity"))

kiri, kanan = st.columns(2)
with kiri:
    grafik("1. Apakah hipertensi dan diabetes menaikkan risiko?", "Hipertensi", "kelompok dengan persentase tertinggi didahulukan untuk pemantauan.", warna="Diabetes")
    grafik("3. Kelompok usia mana yang paling berisiko?", "kelompok_usia", "usia dengan persentase tertinggi diprioritaskan untuk skrining.",
           ["<40", "40-49", "50-59", "60-69", "70+"])
    grafik("5. Apakah obesitas berpengaruh?", "Obesitas", "selisih yang besar mendukung program pengendalian berat badan.")
with kanan:
    grafik("2. Seberapa besar pengaruh merokok?", "smoking_status", "selisih perokok aktif menjadi dasar program berhenti merokok.", ["Never", "Past", "Current"])
    grafik("4. Apakah risiko Urban dan Rural berbeda?", "region", "jika selisihnya kecil, program diberikan merata di kedua wilayah.")

st.subheader("Data bersih (100 baris pertama sesuai filter)")
st.dataframe(f.head(100), hide_index=True)
