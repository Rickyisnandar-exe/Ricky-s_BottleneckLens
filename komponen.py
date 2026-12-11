# ==============================================================================
# komponen.py - Komponen UI responsif yang dipakai ulang di seluruh aplikasi.
# ==============================================================================

import base64
import os
import streamlit as st

from data import AKUN, BATAS, INFO_APLIKASI, KETERANGAN, LOGO_PATH
from logika import (
    format_waktu_wib,
    keterangan_singkat_kpi,
    klasifikasi,
    sapaan_waktu,
    waktu_wib_sekarang,
    warna_status,
)


def muat_logo_base64(path=LOGO_PATH):
    """Membaca file logo menjadi string base64; mengembalikan None jika tidak ditemukan."""
    try:
        if os.path.exists(path):
            with open(path, "rb") as file_logo:
                return base64.b64encode(file_logo.read()).decode("utf-8")
    except OSError:
        return None
    return None


def ikon_chip_cadangan(ukuran=32):
    """Ikon HTML cadangan apabila file assets/logo.png tidak tersedia."""
    return (
        f'<div style="width:{ukuran}px;height:{ukuran}px;border-radius:8px;'
        'background:var(--accent);color:#FFFFFF;font-weight:700;font-size:12px;'
        'display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;">'
        'RBL</div>'
    )


def html_logo(ukuran=32):
    """Menghasilkan tag gambar logo dari assets/logo.png atau ikon cadangan."""
    logo_b64 = muat_logo_base64()
    if logo_b64:
        return (
            f'<img src="data:image/png;base64,{logo_b64}" alt="Logo RBL" '
            f'style="height:{ukuran}px;width:auto;object-fit:contain;display:block;flex-shrink:0;" />'
        )
    return ikon_chip_cadangan(ukuran)


def render_kartu_putih(isi_html, style_ekstra=""):
    """Membungkus potongan HTML di dalam kartu standar yang mengikuti tema."""
    bersih = "\n".join(baris.strip() for baris in isi_html.splitlines() if baris.strip())
    st.html(f'<div class="kartu" style="{style_ekstra}">\n{bersih}\n</div>')


def render_badge(teks, bg, warna_teks, warna_titik):
    """Membuat HTML badge pill bertitik warna untuk tabel dan status."""
    return (
        f'<span class="pill" style="background:{bg};color:{warna_teks};">'
        f'<span class="pill-dot" style="background:{warna_titik};"></span>{teks}</span>'
    )


def render_banner_simulasi():
    """Menampilkan banner catatan bahwa seluruh data merupakan simulasi."""
    st.markdown(
        f"""
        <div class="banner-simulasi">
            <span style="
                width:18px;height:18px;border-radius:50%;border:1.5px solid var(--accent);
                color:var(--accent);font-weight:700;font-size:12px;
                display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;
            ">i</span>
            <span>{INFO_APLIKASI['banner']}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.fragment(run_every=1)
def render_jam_wib():
    """Menampilkan jam WIB real-time (HH:MM pada layar <=768px) dan tanggal bahasa Indonesia."""
    sekarang = waktu_wib_sekarang()
    teks_jam, teks_tanggal = format_waktu_wib(sekarang)
    teks_hhmm = teks_jam[:5]
    teks_detik = teks_jam[5:]
    st.markdown(
        f"""
        <div class="jam-card">
            <div class="jam-waktu">{teks_hhmm}<span class="jam-detik">{teks_detik}</span></div>
            <div class="jam-tanggal">{teks_tanggal}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_bar_jam_tema():
    """Menampilkan jam WIB real-time dan tombol pengalih mode gelap/terang di sidebar."""
    tema_aktif = st.session_state.get("tema", "terang")
    ikon_tema = ":material/dark_mode:" if tema_aktif == "terang" else ":material/light_mode:"
    bantuan_tema = "Aktifkan mode gelap" if tema_aktif == "terang" else "Aktifkan mode terang"

    with st.container(key="sidebar_top_bar"):
        col_jam, col_tema = st.columns([3.2, 1.0], gap="small", vertical_alignment="center")
        with col_jam:
            render_jam_wib()
        with col_tema:
            if st.button("", icon=ikon_tema, help=bantuan_tema, key="btn_tema_sidebar", use_container_width=True):
                st.session_state["tema"] = "gelap" if tema_aktif == "terang" else "terang"
                st.rerun()


def render_header(on_keluar):
    """Menampilkan header utama responsif: sapaan sesuai jam WIB, tombol keluar, dan banner."""
    sekarang = waktu_wib_sekarang()
    sapaan = sapaan_waktu(sekarang.hour)

    with st.container(key="header_bar"):
        col_kiri, col_keluar = st.columns([4.5, 0.9], gap="small", vertical_alignment="center")
        with col_kiri:
            st.markdown(
                f"""
                <h1 class="judul-utama">{sapaan}, {AKUN['nama']}</h1>
                <div style="font-size:14px;color:var(--text-muted);margin-bottom:4px;">
                    {INFO_APLIKASI['subjudul']}
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col_keluar:
            if st.button("Keluar", icon=":material/logout:", key="btn_keluar_header", use_container_width=True):
                on_keluar()

    render_banner_simulasi()


def html_kpi_card(nama, nilai):
    """Menghasilkan string HTML satu kartu metrik KPI."""
    level = klasifikasi(nilai)
    kelas_card = "kpi-card critical" if level == "Critical" else "kpi-card"
    ikon = "⚠" if level == "Critical" else "▤"
    ket = keterangan_singkat_kpi(nama, nilai)
    return (
        f'<div class="{kelas_card}">'
        '  <div class="kpi-header">'
        f'    <span>{nama}</span>'
        f'    <span style="opacity:0.85;">{ikon}</span>'
        '  </div>'
        f'  <div class="kpi-nilai">{nilai}%</div>'
        '  <div class="kpi-track">'
        f'    <div class="kpi-fill" style="width:{nilai}%;"></div>'
        '  </div>'
        f'  <div class="kpi-ket">{ket}</div>'
        '</div>'
    )


def render_kpi_grid(data_aktif):
    """Menampilkan kumpulan kartu metric dalam CSS grid responsif (minmax 170px)."""
    kartu_html = "".join(html_kpi_card(nama, nilai) for nama, nilai in data_aktif.items())
    st.html(f'<div class="kpi-grid">{kartu_html}</div>')


def html_status_baris(nama, nilai, detail=False):
    """Menghasilkan string HTML baris status Normal/Warning/Critical."""
    level = klasifikasi(nilai)
    palet = warna_status(level)
    label_suffix = " (potensi bottleneck)" if level == "Critical" else ""
    rincian_html = ""
    if detail and level != "Normal":
        info = KETERANGAN[nama]
        rincian_html = (
            f'<div class="status-detail" style="border-left-color:{palet["border"]};">'
            f'<div><b>Penyebab:</b> {info["penyebab"]}</div>'
            f'<div><b>Dampak:</b> {info["dampak"]}</div>'
            f'<div><b>Rekomendasi:</b> {info["rekomendasi"]}</div>'
            '</div>'
        )
    return (
        f'<div class="status-row" style="background:{palet["bg"]};margin-bottom:0;">'
        f'  <div class="status-head" style="color:{palet["teks"]};">'
        '    <span>'
        f'      <span class="pill-dot" style="background:{palet["dot"]};margin-right:8px;"></span>'
        f'      {nama}: {nilai}% - {level}{label_suffix}'
        '    </span>'
        f'    <span style="font-size:13px;">{level}</span>'
        '  </div>'
        f'  {rincian_html}'
        '</div>'
    )


def render_status_baris(nama, nilai, detail=False):
    """Menampilkan baris status Normal/Warning/Critical beserta detail jika diminta."""
    st.markdown(
        f'<div style="margin-bottom:10px;">{html_status_baris(nama, nilai, detail=detail)}</div>',
        unsafe_allow_html=True,
    )


def render_grafik_performa(data_aktif, judul, subjudul, label_ref=None, label_aktif="Beban simulasi"):
    """Menampilkan grafik batang ganda (batas aman vs beban simulasi) responsif 100%."""
    nilai_ref = BATAS["normal_maks"]
    if label_ref is None:
        label_ref = f"Batas aman ({nilai_ref}%)"

    kolom_bar = ""
    for nama, nilai in data_aktif.items():
        tinggi_ref = max(6, int(nilai_ref * 1.45))
        tinggi_val = max(6, int(nilai * 1.45))
        kolom_bar += (
            '<div class="chart-col">'
            '  <div class="chart-bars">'
            f'    <div class="chart-bar" title="{label_ref}: {nilai_ref}%" style="height:{tinggi_ref}px;background:var(--bar-base);"></div>'
            f'    <div class="chart-bar" title="{label_aktif}: {nilai}%" style="height:{tinggi_val}px;background:var(--accent);"></div>'
            '  </div>'
            f'  <div class="chart-label">{nama}</div>'
            '</div>'
        )

    render_kartu_putih(
        f"""
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;">
            <div>
                <div class="kartu-judul">{judul}</div>
                <div class="kartu-sub">{subjudul}</div>
            </div>
            <div style="display:flex;gap:14px;font-size:13px;color:var(--text-muted);padding-top:4px;flex-wrap:wrap;">
                <span><span class="pill-dot" style="background:var(--bar-base);margin-right:5px;"></span>{label_ref}</span>
                <span><span class="pill-dot" style="background:var(--accent);margin-right:5px;"></span>{label_aktif}</span>
            </div>
        </div>
        <div class="chart-wrap">
            {kolom_bar}
        </div>
        """,
        style_ekstra="height:100%;",
    )


def panel_kiri_auth(badge_teks):
    """Menampilkan panel gelap kiri dengan logo untuk layar Login dan OTP."""
    st.markdown(
        f"""
        <div class="auth-panel-kiri">
            <div style="display:flex;align-items:center;gap:10px;">
                {html_logo(30)}
                <span style="font-size:15px;font-weight:700;color:#FFFFFF;">{INFO_APLIKASI['nama']}</span>
            </div>
            <div class="auth-mid">
                <span style="
                    display:inline-block;
                    padding:4px 12px;
                    border-radius:999px;
                    border:1px solid rgba(255,255,255,0.22);
                    background:rgba(255,255,255,0.06);
                    font-size:12px;
                    color:#E4E4E7;
                    margin-bottom:10px;
                ">{badge_teks}</span>
                <div class="auth-title">{INFO_APLIKASI['nama']}</div>
                <div style="font-size:14px;color:#D4D4D8;font-weight:500;">
                    {INFO_APLIKASI['subjudul']}
                </div>
            </div>
            <div style="
                border-top:1px solid rgba(255,255,255,0.14);
                padding-top:10px;
                display:flex;
                justify-content:space-between;
                font-size:13px;
                color:#A1A1AA;
            ">
                <span>Developed by</span>
                <span style="color:#FFFFFF;font-weight:600;">{AKUN['nama']}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
