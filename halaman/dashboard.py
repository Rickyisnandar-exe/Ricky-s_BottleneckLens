# ==============================================================================
# halaman/dashboard.py - Menampilkan ringkasan KPI, grafik, dan hasil analisis.
# ==============================================================================

import streamlit as st

from komponen import html_status_baris, render_grafik_performa, render_kartu_putih, render_kpi_grid
from logika import rupiah


def tampil(cfg):
    """Menampilkan halaman Dashboard secara responsif."""
    data = cfg["data_aktif"]
    col_kiri, col_kanan = st.columns([1.25, 1.0], gap="medium")

    with col_kiri:
        render_kpi_grid(data)

    with col_kanan:
        render_grafik_performa(
            data,
            "Grafik performa hardware",
            "Perbandingan utilisasi saat ini terhadap batas aman simulasi",
        )

    st.markdown("<div style='height:4px;'></div>", unsafe_allow_html=True)
    grid_status = "".join(html_status_baris(nama, nilai, detail=False) for nama, nilai in data.items())
    render_kartu_putih(
        f"""
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;flex-wrap:wrap;gap:8px;">
            <div class="kartu-judul">Hasil analisis</div>
            <span style="font-size:14px;color:var(--text-muted);">
                Skenario aktif: <b>{cfg['pilih_skenario']}</b> | Anggaran: <b>{rupiah(cfg['anggaran'])}</b>
            </span>
        </div>
        <div class="hasil-grid">
            {grid_status}
        </div>
        """
    )
