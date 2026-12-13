# ==============================================================================
# halaman/analisis_performa.py - KPI performa, grafik, dan perbandingan skenario.
# ==============================================================================

import streamlit as st

from data import BATAS, SKENARIO
from komponen import render_grafik_performa, render_kartu_putih, render_kpi_grid
from logika import klasifikasi


def tampil(cfg):
    """Menampilkan halaman Analisis Performa secara responsif."""
    data = cfg["data_aktif"]
    render_kpi_grid(data)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
    render_grafik_performa(
        data,
        "Grafik performa hardware",
        "Distribusi beban simulasi pada skenario pengujian aktif.",
        label_ref=f"Batas aman ({BATAS['normal_maks']}%)",
        label_aktif="Beban simulasi",
    )

    # Grafik batang bawaan Streamlit dari dictionary Python tanpa pandas/numpy
    with st.container(key="kartu_bar_chart"):
        st.markdown('<div class="kartu-judul">Grafik performa (Streamlit)</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="kartu-sub">Visualisasi st.bar_chart untuk skenario aktif: <b>{cfg["pilih_skenario"]}</b>.</div>',
            unsafe_allow_html=True,
        )
        st.bar_chart(
            {"Komponen": list(data.keys()), "Penggunaan (%)": list(data.values())},
            x="Komponen",
            y="Penggunaan (%)",
        )

    komponen_urut = list(next(iter(SKENARIO.values())).keys())
    baris_skenario = ""
    for nama_s, nilai_s in SKENARIO.items():
        sel = ""
        for k in komponen_urut:
            v = nilai_s[k]
            warna = "var(--status-critical-text);font-weight:700;" if klasifikasi(v) == "Critical" else (
                "var(--status-warning-text);font-weight:600;" if klasifikasi(v) == "Warning" else "var(--text-main);"
            )
            sel += f'<td style="color:{warna}">{v}%</td>'
        baris_skenario += f"<tr><td><b>{nama_s}</b></td>{sel}</tr>"

    grup_bar = ""
    for nama_s, nilai_s in SKENARIO.items():
        batang = ""
        warna_grup = "var(--accent)" if nama_s == "Berat" else "var(--bar-base)"
        for k in komponen_urut:
            tinggi = max(6, int(nilai_s[k] * 1.25))
            batang += (
                f'<div class="chart-bar" title="{nama_s} - {k}: {nilai_s[k]}%" '
                f'style="height:{tinggi}px;background:{warna_grup};"></div>'
            )
        grup_bar += (
            '<div class="chart-col">'
            f'  <div class="chart-bars" style="height:135px;">{batang}</div>'
            f'  <div class="chart-label">{nama_s}</div>'
            '</div>'
        )

    header_kolom = "".join(f"<th>{k}</th>" for k in komponen_urut)
    render_kartu_putih(
        f"""
        <div class="kartu-judul">Perbandingan tiga skenario</div>
        <div class="kartu-sub">Ringkasan utilisasi komponen (CPU, RAM, Storage I/O, GPU) pada beban kerja Ringan, Sedang, dan Berat.</div>
        <div class="grid-dua-kolom">
            <div class="tabel-scroll">
                <table class="tabel-rbl">
                    <thead><tr><th>Skenario</th>{header_kolom}</tr></thead>
                    <tbody>{baris_skenario}</tbody>
                </table>
            </div>
            <div style="width:100%;">
                <div style="display:flex;justify-content:flex-end;gap:14px;font-size:13px;color:var(--text-muted);margin-bottom:6px;flex-wrap:wrap;">
                    <span><span class="pill-dot" style="background:var(--bar-base);margin-right:4px;"></span>Ringan / Sedang</span>
                    <span><span class="pill-dot" style="background:var(--accent);margin-right:4px;"></span>Berat</span>
                </div>
                <div class="chart-wrap">
                    {grup_bar}
                </div>
            </div>
        </div>
        """
    )
