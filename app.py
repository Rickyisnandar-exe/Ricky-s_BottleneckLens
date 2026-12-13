# ==============================================================================
# app.py - Pintu masuk aplikasi: konfigurasi halaman, tema, autentikasi,
# sidebar, header, dan pemilih halaman utama.
# ==============================================================================

import os
import streamlit as st

from autentikasi import halaman_login, halaman_otp, keluar
from data import (
    AKUN,
    BATAS_INPUT,
    DAFTAR_MENU,
    INFO_APLIKASI,
    LOGO_PATH,
    PENGATURAN_AWAL,
    SKENARIO,
)
from gaya import muat_css
from halaman import (
    akun_saya,
    alternatif_arsitektur,
    analisis_performa,
    bottleneck,
    dashboard,
    io_interconnection,
    kebutuhan_sistem,
    rekomendasi,
    spesifikasi_hardware,
)
from komponen import html_logo, render_bar_jam_tema, render_header
from logika import escape_html, teks_kelompok

# Konfigurasi halaman dan favicon (aman jika file logo tidak ditemukan)
ikon_halaman = LOGO_PATH if os.path.exists(LOGO_PATH) else "⚙️"
st.set_page_config(
    page_title=f"{INFO_APLIKASI['nama']} | {INFO_APLIKASI['subjudul']}",
    page_icon=ikon_halaman,
    layout="wide",
    initial_sidebar_state="collapsed",
)


def gambar_sidebar():
    """Menggambar sidebar jam WIB, pengalih tema, identitas, menu rata kiri, pengaturan, dan keluar."""
    kelompok_teks = escape_html(teks_kelompok(st.session_state.get("anggota", [])))
    with st.sidebar:
        render_bar_jam_tema()
        st.markdown(
            f"""
            <div style="display:flex;align-items:center;gap:10px;margin:10px 0 14px 0;">
                {html_logo(30)}
                <div>
                    <div style="font-size:16px;font-weight:700;color:var(--text-main);line-height:1.15;">{INFO_APLIKASI['nama']}</div>
                    <div style="font-size:14px;color:var(--text-muted);">{INFO_APLIKASI['subjudul']}</div>
                </div>
            </div>
            <div style="background:var(--bg-surface);border:1px solid var(--border-subtle);border-radius:12px;padding:12px 14px;margin-bottom:16px;font-size:14px;">
                <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px;">
                    <span style="color:var(--text-muted);">Nama</span>
                    <span style="font-weight:600;color:var(--text-main);text-align:right;">{AKUN['nama']}</span>
                </div>
                <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px;">
                    <span style="color:var(--text-muted);">NIM</span>
                    <span style="font-weight:600;color:var(--text-main);text-align:right;">{AKUN['nim']}</span>
                </div>
                <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px;">
                    <span style="color:var(--text-muted);">Kelas</span>
                    <span style="font-weight:600;color:var(--text-main);text-align:right;">{AKUN['kelas']}</span>
                </div>
                <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px;">
                    <span style="color:var(--text-muted);">Jurusan</span>
                    <span style="font-weight:600;color:var(--text-main);text-align:right;">{AKUN['jurusan']}</span>
                </div>
                <div style="display:flex;justify-content:space-between;gap:8px;">
                    <span style="color:var(--text-muted);">Kelompok</span>
                    <span style="font-weight:600;color:var(--text-main);text-align:right;">{kelompok_teks}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.container(key="nav_sidebar"):
            for nama_menu, ikon in DAFTAR_MENU:
                jenis = "primary" if st.session_state["menu_aktif"] == nama_menu else "secondary"
                if st.button(nama_menu, icon=ikon, key=f"nav_{nama_menu}", type=jenis, use_container_width=True):
                    st.session_state["menu_aktif"] = nama_menu
                    st.rerun()

        st.divider()
        st.markdown("**Pengaturan kebutuhan sistem**")
        anggaran = st.number_input(
            "Anggaran (Rp)",
            min_value=BATAS_INPUT["anggaran"]["min"],
            max_value=BATAS_INPUT["anggaran"]["max"],
            value=PENGATURAN_AWAL["anggaran"],
            step=BATAS_INPUT["anggaran"]["step"],
        )
        dataset = st.number_input(
            "Ukuran dataset (GB)",
            min_value=BATAS_INPUT["dataset"]["min"],
            max_value=BATAS_INPUT["dataset"]["max"],
            value=PENGATURAN_AWAL["dataset"],
            step=BATAS_INPUT["dataset"]["step"],
        )
        butuh_ram = st.number_input(
            "Kebutuhan RAM (GB)",
            min_value=BATAS_INPUT["butuh_ram"]["min"],
            max_value=BATAS_INPUT["butuh_ram"]["max"],
            value=PENGATURAN_AWAL["butuh_ram"],
            step=BATAS_INPUT["butuh_ram"]["step"],
        )
        butuh_vram = st.number_input(
            "Kebutuhan VRAM GPU (GB)",
            min_value=BATAS_INPUT["butuh_vram"]["min"],
            max_value=BATAS_INPUT["butuh_vram"]["max"],
            value=PENGATURAN_AWAL["butuh_vram"],
            step=BATAS_INPUT["butuh_vram"]["step"],
        )
        butuh_storage = st.number_input(
            "Kebutuhan storage (GB)",
            min_value=BATAS_INPUT["butuh_storage"]["min"],
            max_value=BATAS_INPUT["butuh_storage"]["max"],
            value=PENGATURAN_AWAL["butuh_storage"],
            step=BATAS_INPUT["butuh_storage"]["step"],
        )
        butuh_core = st.number_input(
            "Kebutuhan core CPU",
            min_value=BATAS_INPUT["butuh_core"]["min"],
            max_value=BATAS_INPUT["butuh_core"]["max"],
            value=PENGATURAN_AWAL["butuh_core"],
            step=BATAS_INPUT["butuh_core"]["step"],
        )

        opsi_skenario = list(SKENARIO.keys()) + ["Custom"]
        pilih_skenario = st.selectbox(
            "Skenario pengujian",
            opsi_skenario,
            index=opsi_skenario.index(PENGATURAN_AWAL["skenario"]),
        )

        if pilih_skenario == "Custom":
            st.caption("Atur persentase penggunaan hardware sendiri:")
            nilai_awal = PENGATURAN_AWAL["slider_custom"]
            data_aktif = {
                komponen: st.slider(f"{komponen} (%)", 0, 100, nilai_awal)
                for komponen in next(iter(SKENARIO.values())).keys()
            }
        else:
            data_aktif = SKENARIO[pilih_skenario]

        st.divider()
        if st.button("Keluar", icon=":material/logout:", key="btn_keluar_sidebar", use_container_width=True):
            keluar()

    return {
        "anggaran": anggaran,
        "dataset": dataset,
        "butuh_ram": butuh_ram,
        "butuh_vram": butuh_vram,
        "butuh_storage": butuh_storage,
        "butuh_core": butuh_core,
        "pilih_skenario": pilih_skenario,
        "data_aktif": data_aktif,
    }


def pilih_halaman(menu, konfig):
    """Memanggil fungsi tampil() sesuai menu yang dipilih."""
    if menu == "Dashboard":
        dashboard.tampil(konfig)
    elif menu == "Kebutuhan Sistem":
        kebutuhan_sistem.tampil(konfig)
    elif menu == "Spesifikasi Hardware":
        spesifikasi_hardware.tampil()
    elif menu == "I/O dan Interconnection":
        io_interconnection.tampil()
    elif menu == "Analisis Performa":
        analisis_performa.tampil(konfig)
    elif menu == "Bottleneck":
        bottleneck.tampil(konfig)
    elif menu == "Alternatif Arsitektur":
        alternatif_arsitektur.tampil(konfig)
    elif menu == "Rekomendasi":
        rekomendasi.tampil(konfig)
    elif menu == "Akun Saya":
        akun_saya.tampil()


if "tema" not in st.session_state:
    st.session_state["tema"] = "terang"
if "tahap_auth" not in st.session_state:
    st.session_state["tahap_auth"] = "login"
if "menu_aktif" not in st.session_state:
    st.session_state["menu_aktif"] = "Dashboard"
if "anggota" not in st.session_state:
    st.session_state["anggota"] = []

if st.session_state["tahap_auth"] == "login":
    halaman_login()
elif st.session_state["tahap_auth"] == "otp":
    halaman_otp()
else:
    muat_css(tema=st.session_state["tema"], mode_auth=False)
    konfig = gambar_sidebar()
    render_header(keluar)
    pilih_halaman(st.session_state["menu_aktif"], konfig)
    kelompok_footer = teks_kelompok(st.session_state.get("anggota", []))
    st.caption(
        f"Developed by {AKUN['nama']} | {AKUN['nim']} | Kelompok: {kelompok_footer} | {INFO_APLIKASI['nama']}"
    )
