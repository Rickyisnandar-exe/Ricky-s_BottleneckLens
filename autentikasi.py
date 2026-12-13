# ==============================================================================
# autentikasi.py - Mengatur layar Login, verifikasi OTP, dan proses keluar.
# ==============================================================================

import streamlit as st

from data import AKUN, INFO_APLIKASI
from gaya import muat_css
from komponen import panel_kiri_auth


def keluar():
    """Mengosongkan status login, OTP, dan daftar anggota tanpa menghapus pilihan tema."""
    st.session_state["tahap_auth"] = "login"
    for kunci in ("login_user", "login_pass", "otp_kode", "menu_aktif", "anggota", "pesan_sukses_anggota"):
        st.session_state.pop(kunci, None)
    st.rerun()


def halaman_login():
    """Menampilkan layar login responsif (Nama pengguna = nama, Kata sandi = NIM)."""
    muat_css(tema=st.session_state.get("tema", "terang"), mode_auth=True)
    with st.container(key="auth_card"):
        col_kiri, col_kanan = st.columns([1.0, 1.05], gap="large")
        with col_kiri:
            panel_kiri_auth("Simulasi Computer Machine Learning")
        with col_kanan:
            st.markdown("<div class='auth-spacer'></div>", unsafe_allow_html=True)
            st.markdown(
                "<h2 class='auth-heading'>Halo, Praktikan!</h2>"
                f"<p style='color:var(--text-muted);font-size:14px;margin-bottom:20px;'>Selamat datang di {INFO_APLIKASI['nama']}</p>",
                unsafe_allow_html=True,
            )
            nama_input = st.text_input("Nama pengguna", placeholder="Masukkan nama pengguna", key="login_user")
            sandi_input = st.text_input("Kata sandi", placeholder="Masukkan kata sandi", type="password", key="login_pass")
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            if st.button("Masuk", type="primary", use_container_width=True, key="btn_masuk"):
                if nama_input.strip().lower() == AKUN["nama"].lower() and sandi_input.strip() == AKUN["nim"]:
                    st.session_state["tahap_auth"] = "otp"
                    st.rerun()
                else:
                    st.error("Nama pengguna atau kata sandi tidak sesuai dengan data akun.")


def halaman_otp():
    """Menampilkan layar verifikasi OTP responsif (kode OTP = kelas)."""
    muat_css(tema=st.session_state.get("tema", "terang"), mode_auth=True)
    with st.container(key="auth_card"):
        col_kiri, col_kanan = st.columns([1.0, 1.05], gap="large")
        with col_kiri:
            panel_kiri_auth("Autentikasi Dua Langkah")
        with col_kanan:
            st.markdown("<div class='auth-spacer'></div>", unsafe_allow_html=True)
            st.markdown(
                "<h2 class='auth-heading'>Verifikasi</h2>"
                "<p style='color:var(--text-muted);font-size:14px;margin-bottom:20px;'>Masukkan kode OTP untuk melanjutkan</p>",
                unsafe_allow_html=True,
            )
            otp_input = st.text_input("Kode OTP", placeholder="Masukkan kode OTP (9 karakter)", key="otp_kode")
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            if st.button("Verifikasi", type="primary", use_container_width=True, key="btn_verifikasi"):
                if otp_input.strip().upper() == AKUN["kelas"].upper():
                    st.session_state["tahap_auth"] = "masuk"
                    st.session_state["menu_aktif"] = "Dashboard"
                    st.session_state["anggota"] = []
                    st.rerun()
                else:
                    st.error("Kode OTP salah. Gunakan kode kelas yang terdaftar.")
            if st.button("Kembali ke login", type="secondary", use_container_width=True, key="btn_kembali_login"):
                keluar()
