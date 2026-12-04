import warnings
warnings.filterwarnings("ignore")
import pandas
import streamlit as st
from sklearn.tree import DecisionTreeClassifier
import numpy as np
import time
import random
from datetime import datetime
from collections import deque
import matplotlib.pyplot as plt
import serial
import serial.tools.list_ports
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

# =============== Ini buat bikin tampilannya kayak aplikasi HP, bukan kayak website jadul =====
# =============== INI NUAT JUDUL TITLE ========================================================
st.title("DIAGNOSA KERUSAKAN MOTOR")
# ============== ini buat ganti warna background ==============================================
st.set_page_config(
    page_title="Bengkel Pak Sumitro",
    page_icon="🛵",
    layout="centered"
)
# ===================== INI SIDEBAR MENU DI KIRI UBAH WARNA SIDEBAR =====================
st.sidebar.image("logo.png", width=100)
st.sidebar.title("Menu Bengkel")
st.sidebar.write("SMK AZZAHRA SEPATAN")

menu = st.sidebar.selectbox("Pilih Menu", ["Diagnosa", "Laporan", "Tentang Saya"])
st.sidebar.write(f"Kamu Pilih: {menu}")

st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            background-color: #b3e0f2;  /* Ganti dengan warna yang kamu suka */
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>🛵 BENGKEL PAK SUMITRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Diagnosa Motor Cepat, Tanpa Bongkar!</p>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Selamat Datang Di Bengkel Pak Sumitro Silahkan CEK MOTOR!</p>", unsafe_allow_html=True)
# ==================== ST.TABS PALING PENTING ================================================
tab1, tab2 = st.tabs(["DIAGNOSA", "TENTANG SAYA"])
with tab1:st.write("Pengukuran Kelistrikan Motor: Aki,Busi,Lampu,Tombol CEK Disini")
with tab2:st.write("Helo, Saya pak Sumitro!, Guru Kelistrikan Sepeda Motor, Aplikasi ini Dibuat Dai NOL Untuk SMK")

# ==================== INI METRIC ANGKA GEDE =================================================
m1, m2, m3 = st.columns(3)
with m1:st.metric("Total Motor Dicek", "10 Motor")
with m2:st.metric("Motor Bagus", "7 Motor")
with m3:st.metric("Perlu Servis", "3 Motor")

# =============== Data latih, sama kayak kemarin =================================================
data = {
    "voltase_aki": [12.8, 12.6, 12.5, 12.4, 11.0, 10.5, 12.7, 12.5, 11.2],
    "tegangan_busi": [10.5, 10.0, 9.5, 9.8, 7.0, 6.0, 10.2, 9.2, 7.5],
    "lampu": [1, 1, 0, 1, 0, 0, 1, 0, 0],
    "klakson": [1, 1, 0, 1, 0, 0, 1, 0, 0],
    "starter": [1, 1, 1, 1, 0, 0, 1, 1, 0],
    "hasil": ["bagus", "bagus", "perlu servis", "bagus", "soak", "soak", "bagus", "perlu servis", "soak"]
}
df = pandas.DataFrame(data)
X = df[["voltase_aki", "tegangan_busi", "lampu", "klakson", "starter"]]
y = df["hasil"]
model = DecisionTreeClassifier()
model.fit(X, y)
# =============== INI TOMBOL-TOMBOLNYA =========================================================
aki = st.number_input("Voltase Aki", value=12.5)
busi = st.number_input("Tegangan Busi", value=9.5)
lampu = st.selectbox("Lampu", [1, 0], format_func=lambda x: "Terang" if x==1 else "Redup")
klakson = st.selectbox("Klakson", [1, 0], format_func=lambda x: "Nyaring" if x==1 else "Pelan")
starter = st.selectbox("Starter", [1, 0], format_func=lambda x: "Gampang" if x==1 else "Susah")

if st.button("🔍 CEK MOTOR SEKARANG", use_container_width=True):
    hasil = model.predict([[aki, busi, lampu, klakson, starter]])[0]
    
    if hasil == "bagus":
        st.success("✅ MOTOR BAGUS - Aman, Gas Terus!")
        st.balloons()
    elif hasil == "perlu servis":
        st.warning("⚠️ PERLU SERVIS - Cek Kabel Lampu / Klakson!")
    else:
        st.error("🆘 AKI SOAK - Segera Ganti Aki!")
