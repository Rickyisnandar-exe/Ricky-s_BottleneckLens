# ==============================================================================
# logika.py - Logika perhitungan, klasifikasi, waktu WIB, dan pemformatan.
# ==============================================================================

import datetime

from data import ALTERNATIF, BATAS, KELOMPOK_DEFAULT, NAMA_BULAN, NAMA_HARI

ZONA_WIB = datetime.timezone(datetime.timedelta(hours=7))


def waktu_wib_sekarang():
    """Mengembalikan objek datetime saat ini pada zona waktu WIB (UTC+7)."""
    return datetime.datetime.now(ZONA_WIB)


def format_waktu_wib(dt):
    """Memformat waktu WIB menjadi jam 'HH:MM:SS WIB' dan tanggal bahasa Indonesia."""
    teks_jam = dt.strftime("%H:%M:%S WIB")
    hari = NAMA_HARI[dt.weekday()]
    bulan = NAMA_BULAN[dt.month]
    teks_tanggal = f"{hari}, {dt.day} {bulan} {dt.year}"
    return teks_jam, teks_tanggal


def sapaan_waktu(jam):
    """Menentukan sapaan sesuai jam WIB: 04-10 pagi, 11-14 siang, 15-17 sore, selain itu malam."""
    if 4 <= jam <= 10:
        return "Selamat pagi"
    elif 11 <= jam <= 14:
        return "Selamat siang"
    elif 15 <= jam <= 17:
        return "Selamat sore"
    else:
        return "Selamat malam"


def klasifikasi(nilai):
    """Mengelompokkan persentase beban komponen menjadi Normal, Warning, atau Critical."""
    # Cek ambang tertinggi terlebih dahulu agar tidak tertukar
    if nilai >= BATAS["critical_min"]:
        return "Critical"
    elif nilai >= BATAS["warning_min"]:
        return "Warning"
    else:
        return "Normal"


def warna_status(level):
    """Mengembalikan variabel CSS warna semantik sesuai level klasifikasi."""
    if level == "Critical":
        return {
            "bg": "var(--status-critical-bg)",
            "teks": "var(--status-critical-text)",
            "dot": "var(--status-critical-dot)",
            "border": "var(--status-critical-border)",
        }
    elif level == "Warning":
        return {
            "bg": "var(--status-warning-bg)",
            "teks": "var(--status-warning-text)",
            "dot": "var(--status-warning-dot)",
            "border": "var(--status-warning-border)",
        }
    return {
        "bg": "var(--status-normal-bg)",
        "teks": "var(--status-normal-text)",
        "dot": "var(--status-normal-dot)",
        "border": "var(--status-normal-border)",
    }


def keterangan_singkat_kpi(nama, nilai):
    """Memberikan keterangan singkat di bawah progress bar kartu metrik."""
    level = klasifikasi(nilai)
    if level == "Critical":
        return "Potensi bottleneck tinggi"
    if level == "Warning":
        return "Mendekati ambang batas"
    if nama == "Storage I/O":
        return "Throughput baca/tulis stabil"
    return "Batas normal simulasi"


def rupiah(angka):
    """Memformat bilangan bulat menjadi string mata uang Rupiah."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def inisial_nama(nama):
    """Mengambil maksimal 2 huruf inisial dari nama pengguna."""
    bagian = [b[0].upper() for b in nama.split() if b]
    return "".join(bagian[:2]) if bagian else "U"


def escape_html(teks):
    """Mengamankan karakter khusus HTML (<, >, &, tanda kutip) dari input pengguna."""
    return (
        str(teks)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )


def teks_kelompok(daftar_anggota):
    """Mengembalikan ringkasan kelompok: 'Mandiri' jika kosong, atau '<jumlah + 1> orang'."""
    if not daftar_anggota:
        return KELOMPOK_DEFAULT
    return f"{len(daftar_anggota) + 1} orang"


def kebutuhan_terpenuhi(alt, butuh_ram, butuh_vram, butuh_storage, butuh_core):
    """Mengecek apakah satu alternatif arsitektur memenuhi seluruh kebutuhan minimum."""
    return (
        alt["RAM (GB)"] >= butuh_ram
        and alt["VRAM (GB)"] >= butuh_vram
        and alt["Storage (GB)"] >= butuh_storage
        and alt["Core"] >= butuh_core
    )


def kebutuhan_melebihi_kapasitas(butuh_ram, butuh_vram, butuh_storage, butuh_core):
    """Mencari parameter kebutuhan yang melampaui kapasitas konfigurasi terbesar di ALTERNATIF."""
    maks_ram = max(a["RAM (GB)"] for a in ALTERNATIF)
    maks_vram = max(a["VRAM (GB)"] for a in ALTERNATIF)
    maks_storage = max(a["Storage (GB)"] for a in ALTERNATIF)
    maks_core = max(a["Core"] for a in ALTERNATIF)

    kendala = []
    if butuh_ram > maks_ram:
        kendala.append(f"RAM ({butuh_ram} GB > maks {maks_ram} GB)")
    if butuh_vram > maks_vram:
        kendala.append(f"VRAM ({butuh_vram} GB > maks {maks_vram} GB)")
    if butuh_storage > maks_storage:
        kendala.append(f"storage ({butuh_storage} GB > maks {maks_storage} GB)")
    if butuh_core > maks_core:
        kendala.append(f"core ({butuh_core} > maks {maks_core})")
    return kendala


def evaluasi_alternatif(butuh_ram, butuh_vram, butuh_storage, butuh_core, anggaran):
    """Memilih rekomendasi terbaik dan menentukan cabang status (3a, 3b, atau 3c)."""
    hasil = []
    for alt in ALTERNATIF:
        memenuhi = kebutuhan_terpenuhi(alt, butuh_ram, butuh_vram, butuh_storage, butuh_core)
        sesuai_anggaran = alt["Biaya"] <= anggaran
        hasil.append({
            **alt,
            "memenuhi": memenuhi,
            "sesuai_anggaran": sesuai_anggaran,
        })

    # Saring konfigurasi yang memenuhi kebutuhan teknis, lalu cek batas anggaran
    layak = [h for h in hasil if h["memenuhi"]]
    dalam_anggaran = [h for h in layak if h["sesuai_anggaran"]]
    terpilih = min(dalam_anggaran, key=lambda x: x["Biaya"]) if dalam_anggaran else None
    termurah_layak = min(layak, key=lambda x: x["Biaya"]) if layak else None
    return hasil, terpilih, termurah_layak


def pilih_rekomendasi(butuh_ram, butuh_vram, butuh_storage, butuh_core, anggaran):
    """Menentukan hasil rekomendasi dalam tiga cabang: terpenuhi, melebihi anggaran, atau gagal kebutuhan."""
    _, terpilih, termurah_layak = evaluasi_alternatif(
        butuh_ram, butuh_vram, butuh_storage, butuh_core, anggaran
    )
    # Cabang 3a: ada konfigurasi yang memenuhi kebutuhan dan masuk anggaran
    if terpilih:
        return {"cabang": "3a", "konfigurasi": terpilih, "sisa_anggaran": anggaran - terpilih["Biaya"]}
    # Cabang 3b: ada konfigurasi yang memenuhi kebutuhan tetapi melebihi anggaran
    if termurah_layak:
        return {
            "cabang": "3b",
            "konfigurasi": termurah_layak,
            "kekurangan": termurah_layak["Biaya"] - anggaran,
        }
    # Cabang 3c: tidak ada konfigurasi yang memenuhi kebutuhan minimum
    return {
        "cabang": "3c",
        "kendala": kebutuhan_melebihi_kapasitas(butuh_ram, butuh_vram, butuh_storage, butuh_core),
    }
