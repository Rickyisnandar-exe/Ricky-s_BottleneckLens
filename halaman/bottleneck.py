# ==============================================================================
# halaman/bottleneck.py - Deteksi potensi bottleneck dan rincian 3 skenario.
# ==============================================================================

import streamlit as st

from data import CERITA_BERAT, INFO_APLIKASI, SKENARIO
from komponen import html_status_baris, render_kartu_putih, render_status_baris
from logika import klasifikasi


def tampil(cfg):
    """Menampilkan halaman Bottleneck beserta evaluasi tiga skenario uji."""
    data = cfg["data_aktif"]

    # Tampilkan status dan penjelasan penyebab/dampak/rekomendasi tiap komponen aktif
    daftar_status = "".join(
        f'<div style="margin-bottom:10px;">{html_status_baris(nama, nilai, detail=True)}</div>'
        for nama, nilai in data.items()
    )
    render_kartu_putih(
        f"""
        <div class="kartu-judul">Deteksi potensi bottleneck</div>
        <div class="kartu-sub">Evaluasi titik hambat komponen pada skenario aktif: <b>{cfg['pilih_skenario']}</b>.</div>
        {daftar_status}
        """
    )

    # Ringkasan kondisi sistem: dahulukan komponen Critical, lalu Warning, lalu Normal
    kritis = [k for k, v in data.items() if klasifikasi(v) == "Critical"]
    waspada = [k for k, v in data.items() if klasifikasi(v) == "Warning"]
    if kritis:
        st.error("Potensi bottleneck terdeteksi pada: " + ", ".join(kritis))
    elif waspada:
        st.warning("Belum ada komponen Critical, tetapi ada komponen Warning: " + ", ".join(waspada))
    else:
        st.success("Sistem seimbang, seluruh komponen berada pada status Normal.")

    # Tampilkan penjelasan alur hambatan khusus pada skenario Berat
    if cfg["pilih_skenario"] == "Berat":
        st.info(CERITA_BERAT)

    st.caption(INFO_APLIKASI["catatan_ambang"])

    # Rincian perbandingan ketiga skenario baku (Ringan, Sedang, Berat)
    st.subheader("Hasil pengujian tiga skenario")
    for nama_s, nilai_s in SKENARIO.items():
        with st.expander(f"Skenario {nama_s}", expanded=(nama_s == "Berat")):
            for k, v in nilai_s.items():
                render_status_baris(k, v, detail=True)
            if nama_s == "Berat":
                st.info(CERITA_BERAT)
