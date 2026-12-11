# ==============================================================================
# halaman/alternatif_arsitektur.py - Perbandingan alternatif dan grafik biaya.
# ==============================================================================

from komponen import render_badge, render_kartu_putih
from logika import evaluasi_alternatif, rupiah


def tampil(cfg):
    """Menampilkan halaman Alternatif Arsitektur."""
    hasil, terpilih, _ = evaluasi_alternatif(
        cfg["butuh_ram"], cfg["butuh_vram"], cfg["butuh_storage"], cfg["butuh_core"], cfg["anggaran"]
    )

    baris_alt = ""
    for a in hasil:
        cls_row = ' class="terpilih"' if terpilih and a["Nama"] == terpilih["Nama"] else ""
        badge_ang = (
            render_badge("Sesuai", "var(--status-normal-bg)", "var(--status-normal-text)", "var(--status-normal-dot)")
            if a["sesuai_anggaran"]
            else render_badge("Melebihi", "var(--status-critical-bg)", "var(--status-critical-text)", "var(--status-critical-dot)")
        )
        badge_keb = (
            render_badge("Terpenuhi", "var(--status-normal-bg)", "var(--status-normal-text)", "var(--status-normal-dot)")
            if a["memenuhi"]
            else render_badge("Belum terpenuhi", "var(--status-critical-bg)", "var(--status-critical-text)", "var(--status-critical-dot)")
        )
        baris_alt += (
            f"<tr{cls_row}>"
            f"<td><b>{a['Nama']}</b></td>"
            f"<td>{a['CPU']}</td>"
            f"<td>{a['Core']}</td>"
            f"<td>{a['RAM (GB)']}</td>"
            f"<td>{a['VRAM (GB)']}</td>"
            f"<td>{a['Storage (GB)']}</td>"
            f"<td>{rupiah(a['Biaya'])}</td>"
            f"<td>{badge_ang}</td>"
            f"<td>{badge_keb}</td>"
            "</tr>"
        )

    render_kartu_putih(
        f"""
        <div class="kartu-judul">Perbandingan alternatif</div>
        <div class="kartu-sub">Evaluasi tiga kandidat konfigurasi terhadap batas anggaran {rupiah(cfg['anggaran'])} dan kebutuhan minimum sistem.</div>
        <div class="tabel-scroll">
            <table class="tabel-rbl">
                <thead>
                    <tr>
                        <th>Konfigurasi</th><th>CPU</th><th>Core</th><th>RAM (GB)</th>
                        <th>VRAM (GB)</th><th>Storage (GB)</th><th>Biaya</th>
                        <th>Anggaran</th><th>Kebutuhan</th>
                    </tr>
                </thead>
                <tbody>{baris_alt}</tbody>
            </table>
        </div>
        """
    )

    maks_biaya = max([a["Biaya"] for a in hasil] + [cfg["anggaran"]])
    baris_biaya = ""
    for a in hasil:
        persen = min(100, int(a["Biaya"] / maks_biaya * 100))
        is_terpilih = terpilih and a["Nama"] == terpilih["Nama"]
        warna_bar = "var(--accent)" if is_terpilih else "var(--bar-base)"
        label_nama = f"{a['Nama']} (Terpilih)" if is_terpilih else a["Nama"]
        baris_biaya += (
            '<div style="margin-bottom:14px;">'
            '  <div style="display:flex;justify-content:space-between;font-size:0.84rem;font-weight:600;color:var(--text-main);margin-bottom:6px;">'
            f'    <span>{label_nama}</span><span>{rupiah(a["Biaya"])}</span>'
            '  </div>'
            '  <div style="width:100%;height:12px;background:var(--bg-surface);border-radius:999px;overflow:hidden;">'
            f'    <div style="width:{persen}%;height:100%;background:{warna_bar};border-radius:999px;"></div>'
            '  </div>'
            '</div>'
        )

    render_kartu_putih(
        f"""
        <div style="display:flex;justify-content:space-between;align-items:flex-start;">
            <div>
                <div class="kartu-judul">Biaya</div>
                <div class="kartu-sub">Perbandingan estimasi biaya simulasi terhadap pagu anggaran {rupiah(cfg['anggaran'])}.</div>
            </div>
            <span style="font-size:0.8rem;color:var(--text-muted);">Batas anggaran: {rupiah(cfg['anggaran'])}</span>
        </div>
        {baris_biaya}
        """
    )
