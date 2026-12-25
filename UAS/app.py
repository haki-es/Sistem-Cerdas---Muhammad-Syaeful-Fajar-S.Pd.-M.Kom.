from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Taksir Motor Bekas", page_icon="🏍️")

BASE = Path(__file__).parent  # folder tempat file ini berada
data = joblib.load(BASE / "model.pkl")
model, fitur, m = data["model"], data["fitur"], data["metrik"]

st.title("🏍️ Taksir Harga Motor Bekas")
st.write("Perkiraan harga jual dari data iklan motor bekas di India (rupee, ₹).")

harga_baru = st.number_input("Harga motor baru (₹)", 30000, 1000000, 90000, 5000)
tahun = st.slider("Tahun produksi", 2000, 2020, 2016)
km = st.number_input("Jarak tempuh (km)", 0, 200000, 20000, 1000)
pemilik = st.selectbox("Pemilik ke berapa", [1, 2, 3, 4])
penjual = st.radio("Penjual", ["Individual", "Dealer"], horizontal=True)

if st.button("Hitung harga", type="primary"):
    baris = pd.DataFrame([[np.log(harga_baru), 2020 - tahun, km, pemilik,
                           int(penjual == "Dealer")]], columns=fitur)
    harga = np.exp(model.predict(baris))[0]
    st.metric("Perkiraan harga bekas", f"₹ {harga:,.0f}")
    st.caption(f"Sekitar {harga / harga_baru:.0%} dari harga baru.")

with st.expander("Seberapa akurat model ini?"):
    st.write(f"R² data uji: **{m['r2']:.2f}**")
    st.write(f"Rata-rata meleset (MAE): **₹ {m['mae']:,.0f}**")
    st.write(f"Data latih {m['n_latih']} baris, data uji {m['n_uji']} baris.")
