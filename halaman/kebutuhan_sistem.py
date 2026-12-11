# ==============================================================================
# halaman/kebutuhan_sistem.py - Menampilkan identifikasi kebutuhan sistem ML.
# ==============================================================================

import streamlit as st

from data import INFO_APLIKASI
from komponen import render_kartu_putih
from logika import rupiah


def tampil(cfg):
    """Menampilkan halaman Kebutuhan Sistem."""
    baris_kebutuhan = [
        ("Studi kasus", INFO_APLIKASI["subjudul"]),
        ("Workload", "GPU-intensive + Memory-intensive (training deep learning)"),
        ("Anggaran", f"Maksimal {rupiah(cfg['anggaran'])}"),
        ("Ukuran dataset", f"{cfg['dataset']} GB"),
        ("RAM minimum", f"{cfg['butuh_ram']} GB DDR5 dual-channel"),
        ("VRAM GPU minimum", f"{cfg['butuh_vram']} GB GDDR6/GDDR6X"),
        ("Storage minimum", f"{cfg['butuh_storage']:,} GB SSD NVMe PCIe Gen 4".replace(",", ".")),
        ("Core minimum", f"{cfg['butuh_core']} Core fisik untuk orkestrasi data loader"),
    ]
    isi_tabel = "".join(f"<tr><td><b>{p}</b></td><td>{k}</td></tr>" for p, k in baris_kebutuhan)
    render_kartu_putih(
        f"""
        <div class="kartu-judul">Identifikasi kebutuhan sistem</div>
        <div class="kartu-sub">Ringkasan parameter minimum untuk menjalankan pelatihan model Machine Learning.</div>
        <div class="tabel-scroll">
            <table class="tabel-rbl">
                <thead><tr><th style="width:28%;">Parameter</th><th>Kebutuhan</th></tr></thead>
                <tbody>{isi_tabel}</tbody>
            </table>
        </div>
        <p class="teks-isi" style="margin-top:16px;color:var(--text-muted);">
            Sistem digunakan untuk melatih model Machine Learning: dataset dibaca dari storage,
            dimuat ke RAM, diproses oleh CPU, lalu dihitung paralel oleh GPU. Apabila kapasitas RAM
            atau VRAM berada di bawah kebutuhan dataset, proses training akan melambat akibat paging ke storage.
        </p>
        """
    )
    if cfg["dataset"] > cfg["butuh_storage"]:
        st.warning("Ukuran dataset melebihi kebutuhan storage. Tambah kapasitas storage.")
