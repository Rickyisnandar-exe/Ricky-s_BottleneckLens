# ==============================================================================
# halaman/io_interconnection.py - Diagram topologi I/O dan daftar jalur bus.
# ==============================================================================

from data import INFO_APLIKASI, JALUR_IO
from komponen import render_kartu_putih


def tampil():
    """Menampilkan halaman I/O dan Interconnection."""
    diagram_html = """
    <div class="io-wrap">
        <div class="io-canvas">
            <div class="io-line" style="left:379px;top:62px;width:2px;height:54px;"></div>
            <div class="io-line" style="left:158px;top:145px;width:152px;height:2px;"></div>
            <div class="io-line io-line-accent" style="left:450px;top:145px;width:152px;height:2.5px;"></div>
            <div class="io-line io-line-accent io-line-nvme"></div>
            <div class="io-line io-line-chipset"></div>
            <div class="io-line io-line-muted io-line-sata"></div>
            <div class="io-line io-line-muted io-line-usb"></div>
            <div class="io-line io-line-muted io-line-net"></div>

            <div class="io-node" style="left:300px;top:18px;width:160px;height:44px;">Cache (L1 / L2 / L3)</div>
            <div class="io-node" style="left:42px;top:122px;width:116px;height:48px;">RAM</div>
            <div class="io-node io-node-cpu" style="left:310px;top:116px;width:140px;height:60px;">
                <span style="font-size:0.95rem;">CPU</span>
                <span style="font-size:0.68rem;font-weight:500;color:#A1A1AA;">Pusat Komputasi</span>
            </div>
            <div class="io-node io-node-gpu" style="left:602px;top:122px;width:116px;height:48px;">GPU</div>
            <div class="io-node" style="left:110px;top:234px;width:144px;height:46px;">SSD NVMe</div>
            <div class="io-node" style="left:500px;top:234px;width:114px;height:46px;">Chipset</div>

            <div class="io-node io-node-small" style="left:668px;top:198px;width:82px;height:30px;">SATA</div>
            <div class="io-node io-node-small" style="left:668px;top:242px;width:82px;height:30px;">USB</div>
            <div class="io-node io-node-small" style="left:668px;top:286px;width:82px;height:30px;">Jaringan</div>

            <div class="io-pill" style="left:192px;top:134px;width:84px;height:24px;">Memory Bus</div>
            <div class="io-pill io-pill-accent" style="left:488px;top:134px;width:76px;height:24px;">PCIe x16</div>
            <div class="io-pill io-pill-accent" style="left:230px;top:193px;width:66px;height:24px;">PCIe x4</div>
        </div>
    </div>
    """
    render_kartu_putih(
        f"""
        <div class="kartu-judul">Hubungan antar komponen</div>
        <div class="kartu-sub">Topologi jalur bus dan interkoneksi pada {INFO_APLIKASI['subjudul']}.</div>
        {diagram_html}
        """
    )

    baris_io = "".join(
        f"<tr><td><b>{j['Interconnection']}</b></td><td>{j['Fungsi']}</td></tr>"
        for j in JALUR_IO
    )
    render_kartu_putih(
        f"""
        <div class="kartu-judul">Daftar jalur interkoneksi</div>
        <div class="tabel-scroll" style="margin-top:10px;">
            <table class="tabel-rbl">
                <thead><tr><th style="width:24%;">Interconnection</th><th>Fungsi</th></tr></thead>
                <tbody>{baris_io}</tbody>
            </table>
        </div>
        <p class="teks-isi" style="margin-top:12px;color:var(--text-muted);">
            Pada Machine Learning, lebar jalur PCIe ke GPU dan bandwidth Memory Bus sangat memengaruhi kecepatan pemindahan data dari RAM ke VRAM.
        </p>
        """
    )
