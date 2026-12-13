# ==============================================================================
# halaman/rekomendasi.py - Rekomendasi solusi dalam 3 cabang evaluasi.
# ==============================================================================

import streamlit as st

from data import INFO_APLIKASI, KETERANGAN
from komponen import html_status_baris, render_badge, render_kartu_putih
from logika import klasifikasi, pilih_rekomendasi, rupiah


def tampil(cfg):
    """Menampilkan halaman Rekomendasi dengan tiga cabang keputusan."""
    hasil = pilih_rekomendasi(
        cfg["butuh_ram"], cfg["butuh_vram"], cfg["butuh_storage"], cfg["butuh_core"], cfg["anggaran"]
    )
    data = cfg["data_aktif"]
    blok_utama = ""

    # Cabang 3a: memenuhi kebutuhan minimum DAN masuk batas anggaran
    if hasil["cabang"] == "3a":
        terpilih = hasil["konfigurasi"]
        sisa = hasil["sisa_anggaran"]
        badge_ok = render_badge(
            "Optimal & Sesuai Anggaran",
            "var(--status-normal-bg)",
            "var(--status-normal-text)",
            "var(--status-normal-dot)",
        )
        blok_utama = f"""
        <div style="border:1px solid var(--border-subtle);border-left:5px solid var(--accent);border-radius:14px;padding:18px 20px;background:var(--bg-card);margin-bottom:16px;">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:14px;">
                <div style="font-size:1.15rem;font-weight:700;color:var(--text-main);">Konfigurasi terpilih: {terpilih['Nama']}</div>
                {badge_ok}
            </div>
            <div class="rekom-grid" style="padding-bottom:14px;border-bottom:1px solid var(--row-divider);">
                <div><div style="font-size:12px;color:var(--text-muted);">CPU</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{terpilih['CPU']} ({terpilih['Core']} Core)</div></div>
                <div><div style="font-size:12px;color:var(--text-muted);">RAM</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{terpilih['RAM (GB)']} GB DDR5</div></div>
                <div><div style="font-size:12px;color:var(--text-muted);">VRAM</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{terpilih['VRAM (GB)']} GB GDDR6</div></div>
                <div><div style="font-size:12px;color:var(--text-muted);">Storage</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{terpilih['Storage (GB)']} GB NVMe</div></div>
                <div><div style="font-size:12px;color:var(--text-muted);">Total biaya</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{rupiah(terpilih['Biaya'])}</div></div>
                <div><div style="font-size:12px;color:var(--text-muted);">Sisa anggaran</div><div style="font-weight:700;font-size:14px;color:var(--text-main);">{rupiah(sisa)}</div></div>
            </div>
            <p class="teks-isi" style="margin:12px 0 0 0;color:var(--text-muted);">
                <b>Alasan:</b> Konfigurasi {terpilih['Nama']} merupakan pilihan termurah yang memenuhi seluruh kebutuhan minimum sistem
                ({cfg['butuh_core']} core, {cfg['butuh_ram']} GB RAM, {cfg['butuh_vram']} GB VRAM, {cfg['butuh_storage']} GB storage)
                tanpa melebihi batas anggaran {rupiah(cfg['anggaran'])}.
            </p>
        </div>
        """

    grid_status = "".join(html_status_baris(nama, nilai, detail=False) for nama, nilai in data.items())
    perlu_saran = [k for k, v in data.items() if klasifikasi(v) != "Normal"]
    saran_html = ""
    if perlu_saran:
        item_saran = "".join(
            f"<li><b>{k} ({klasifikasi(data[k])}):</b> {KETERANGAN[k]['rekomendasi']}</li>"
            for k in perlu_saran
        )
        saran_html = (
            "<hr style='border:none;border-top:1px solid var(--border-subtle);margin:14px 0;'>"
            "<div style='font-weight:700;color:var(--text-main);margin-bottom:6px;'>Saran perbaikan untuk bottleneck</div>"
            f"<ul class='teks-isi' style='margin:0 0 0 18px;color:var(--text-main);'>{item_saran}</ul>"
        )

    render_kartu_putih(
        f"""
        <div class="kartu-judul" style="margin-bottom:14px;">Rekomendasi solusi</div>
        {blok_utama}
        <div class="hasil-grid">
            {grid_status}
        </div>
        {saran_html}
        """
    )

    # Cabang 3b: ada yang memenuhi kebutuhan tetapi biaya melebihi anggaran
    if hasil["cabang"] == "3b":
        termurah = hasil["konfigurasi"]
        kekurangan = hasil["kekurangan"]
        st.error(
            f"Tidak ada konfigurasi yang memenuhi kebutuhan dalam anggaran {rupiah(cfg['anggaran'])}. "
            f"Konfigurasi minimum yang memenuhi kebutuhan adalah {termurah['Nama']} ({rupiah(termurah['Biaya'])}), "
            f"dengan kekurangan anggaran sebesar {rupiah(kekurangan)}."
        )
    # Cabang 3c: tidak ada konfigurasi yang memenuhi kebutuhan minimum
    elif hasil["cabang"] == "3c":
        teks_kendala = ", ".join(hasil["kendala"])
        st.error(
            f"Tidak ada konfigurasi yang memenuhi seluruh kebutuhan sistem. "
            f"Parameter yang melebihi kapasitas konfigurasi terbesar: {teks_kendala}."
        )

    st.caption(INFO_APLIKASI["catatan_ambang"])
