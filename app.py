# app.py — VERSI FINAL (TANPA ERROR!)
import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Procurement", layout="wide")
st.title("AI PROCUREMENT DASHBOARD")
st.markdown("### Hemat Rp 54,5 Miliar + Cegah Telat Bayar")

# Baca file
try:
    over = pd.read_excel('laporan_hemat_234juta.xlsx', engine='openpyxl')
    risiko = pd.read_excel('vendor_berisiko.xlsx', engine='openpyxl')
except FileNotFoundError:
    st.error("File tidak ditemukan! Pastikan `laporan_hemat_234juta.xlsx` dan `vendor_berisiko.xlsx` ada di folder ini.")
    st.stop()

# Metric
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Penghematan", f"Rp {over['hemat'].sum():,.0f}")
    st.metric("Overcharge", f"{len(over):,} invoice")
with col2:
    st.metric("Invoice Telat", len(risiko))
    st.metric("Vendor Berisiko", risiko['vendor'].nunique())

# Tabel
st.markdown("---")
st.subheader("Vendor Berisiko Telat Bayar")
st.dataframe(risiko[['invoice_id', 'vendor', 'quantity', 'unit_price', 'total']])

# Download Button - VERSI SIMPLIFIED
csv = risiko.to_csv(index=False)
st.download_button(
    label="📥 Download CSV",
    data=csv,
    file_name="laporan_telat_bayar.csv",
    mime="text/csv"
)

st.success("Aplikasi berjalan dengan baik! 🎉")