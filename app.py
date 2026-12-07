"""
Landing page Lestara Enviro untuk Streamlit Community Cloud.

Cara kerja: file ini membaca landing.html lalu menampilkannya penuh satu layar.
Yang perlu Anda ubah cukup bagian PENGATURAN di bawah.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ================== PENGATURAN ==================
# Nomor WhatsApp: format internasional TANPA tanda +, spasi, atau tanda hubung.
# Contoh: 6281234567890  (08123... menjadi 628123...)
# Selama masih kosong, tombol WhatsApp hanya menggulir ke bagian Kontak.
WA_NUMBER = ""
# ================================================

st.set_page_config(
    page_title="Lestara Enviro · Sensor surya, ERP, dan pasar tani",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Sembunyikan tampilan bawaan Streamlit agar halaman tampil penuh seperti website biasa.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
      #MainMenu, footer, [data-testid="stStatusWidget"] {display:none !important;}
      .stApp {background: #0f1a14;}
      .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important;}
      [data-testid="stVerticalBlock"] {gap:0 !important;}
      iframe {display:block; width:100% !important; height:100vh !important; height:100dvh !important; border:0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "landing.html").read_text(encoding="utf-8")
digits = "".join(ch for ch in WA_NUMBER if ch.isdigit())
html = html.replace("__WA_NUMBER__", digits)

components.html(html, height=900, scrolling=True)
