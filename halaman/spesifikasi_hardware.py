# ==============================================================================
# halaman/spesifikasi_hardware.py - Menampilkan spesifikasi awal dan hierarki cache.
# ==============================================================================

import streamlit as st

from data import HIERARKI_CACHE, SPESIFIKASI
from komponen import render_kartu_putih


def tampil():
    """Menampilkan halaman Spesifikasi Hardware."""
    col_kiri, col_kanan = st.columns([1.65, 1.0], gap="medium")
    with col_kiri:
        baris_spek = "".join(
            f"<tr><td><b>{item['Komponen']}</b></td><td>{item['Spesifikasi']}</td></tr>"
            for item in SPESIFIKASI
        )
        render_kartu_putih(
            f"""
            <div class="kartu-judul">Spesifikasi konfigurasi awal</div>
            <div class="kartu-sub">Konfigurasi perangkat keras acuan sebelum optimasi bottleneck.</div>
            <div class="tabel-scroll">
                <table class="tabel-rbl">
                    <thead><tr><th style="width:32%;">Komponen</th><th>Spesifikasi</th></tr></thead>
                    <tbody>{baris_spek}</tbody>
                </table>
            </div>
            """
        )

    with col_kanan:
        kartu_cache = "".join(
            f'<div style="background:var(--bg-surface);border:1px solid var(--border-subtle);border-radius:12px;padding:14px 16px;margin-bottom:12px;">'
            f'<div style="font-weight:700;font-size:15px;color:var(--text-main);margin-bottom:4px;">{c["judul"]}</div>'
            f'<div class="teks-isi" style="color:var(--text-muted);">{c["isi"]}</div>'
            '</div>'
            for c in HIERARKI_CACHE
        )
        render_kartu_putih(
            f"""
            <div class="kartu-judul">Hierarki cache</div>
            <div class="kartu-sub">Tingkatan memori cepat di dalam CPU.</div>
            {kartu_cache}
            <div class="teks-isi" style="color:var(--text-muted);padding-top:4px;">
                <b>VRAM</b> adalah memori khusus GPU. Pada Machine Learning, ukuran model dan batch dibatasi oleh kapasitas VRAM.
            </div>
            """
        )
