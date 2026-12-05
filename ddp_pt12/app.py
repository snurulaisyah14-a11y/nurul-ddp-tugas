import pandas as pd
import streamlit as st
from pathlib import Path

st.title("Dashboard Pengeluaran Bulanan")

# Membaca data CSV
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "pengeluaran.csv")

# Filter bulan
bulan = st.sidebar.selectbox(
    "Pilih Bulan",
    df["bulan"].unique()
)

data = df[df["bulan"] == bulan]

# Menghitung total dan rata-rata pengeluaran
kol1, kol2 = st.columns(2)

total = data["jumlah"].sum()
rata = round(data["jumlah"].mean(), 0)

kol1.metric(
    "Total Pengeluaran",
    f"Rp {total:,.0f}"
)

kol2.metric(
    "Rata-rata Pengeluaran",
    f"Rp {rata:,.0f}"
)

# Tab tabel dan grafik
tab1, tab2 = st.tabs(["Tabel", "Grafik"])

with tab1:
    st.subheader("Data Pengeluaran")
    st.dataframe(data, use_container_width=True)

with tab2:
    st.subheader("Grafik Pengeluaran")
    st.bar_chart(
        data,
        x="kategori",
        y="jumlah"
    )