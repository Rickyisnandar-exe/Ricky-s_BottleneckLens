# ==============================================================================
# data.py - Satu sumber seluruh data simulasi, akun, batas ambang, dan teks.
# ==============================================================================

LOGO_PATH = "assets/logo.png"

INFO_APLIKASI = {
    "nama": "Ricky's BottleneckLens",
    "subjudul": "Workstation Computer Machine Learning",
    "banner": "Seluruh angka performa, spesifikasi contoh, dan harga adalah data simulasi, bukan monitoring langsung.",
    "catatan_ambang": "Ambang simulasi: 0-69% Normal, 70-84% Warning, 85-100% Critical. Ambang ini bukan bukti pasti bottleneck perangkat nyata.",
}

AKUN = {
    "nama": "Ricky Isnandar",
    "nim": "261011400029",
    "kelas": "01TPLP001",
    "jurusan": "Teknik Informatika S-1",
    "universitas": "Universitas Pamulang",
}

KELOMPOK_DEFAULT = "Mandiri"
MAKS_ANGGOTA = 10
MAKS_KARAKTER_ANGGOTA = 60

PENGATURAN_AWAL = {
    "anggaran": 25_000_000,
    "dataset": 120,
    "butuh_ram": 32,
    "butuh_vram": 12,
    "butuh_storage": 1000,
    "butuh_core": 12,
    "skenario": "Berat",
    "slider_custom": 50,
}

BATAS_INPUT = {
    "anggaran": {"min": 5_000_000, "max": 200_000_000, "step": 500_000},
    "dataset": {"min": 1, "max": 2000, "step": 10},
    "butuh_ram": {"min": 8, "max": 256, "step": 8},
    "butuh_vram": {"min": 4, "max": 48, "step": 2},
    "butuh_storage": {"min": 128, "max": 8000, "step": 128},
    "butuh_core": {"min": 2, "max": 64, "step": 2},
}

# Ambang klasifikasi persentase penggunaan hardware
BATAS = {
    "normal_maks": 69,
    "warning_min": 70,
    "critical_min": 85,
}

# Data skenario uji simulasi (persentase utilisasi CPU, RAM, Storage I/O, dan GPU)
# Ringan: semua Normal; Sedang: hanya RAM Warning; Berat: suplai data Critical, GPU Warning
SKENARIO = {
    "Ringan": {"CPU": 20, "RAM": 30, "Storage I/O": 15, "GPU": 41},
    "Sedang": {"CPU": 65, "RAM": 75, "Storage I/O": 50, "GPU": 64},
    "Berat": {"CPU": 95, "RAM": 90, "Storage I/O": 88, "GPU": 78},
}

CERITA_BERAT = (
    "Jalur penyuplai data (CPU, RAM, dan Storage I/O) berada pada kondisi penuh (Critical), "
    "sehingga GPU belum dapat dimanfaatkan maksimal karena menunggu suplai data."
)

# Spesifikasi konfigurasi awal workstation
SPESIFIKASI = [
    {"Komponen": "CPU", "Spesifikasi": "AMD Ryzen 5 7600 (contoh simulasi)"},
    {"Komponen": "Arsitektur", "Spesifikasi": "x86-64 Zen 4"},
    {"Komponen": "Core / Thread", "Spesifikasi": "6 core / 12 thread"},
    {"Komponen": "Clock", "Spesifikasi": "3,8 GHz dasar / 5,1 GHz boost"},
    {"Komponen": "Cache L1", "Spesifikasi": "384 KB (64 KB per core: 32 KB instruksi + 32 KB data)"},
    {"Komponen": "Cache L2", "Spesifikasi": "6 MB (1 MB per core)"},
    {"Komponen": "Cache L3", "Spesifikasi": "32 MB shared"},
    {"Komponen": "RAM", "Spesifikasi": "16 GB DDR5-5200 dual channel"},
    {"Komponen": "GPU", "Spesifikasi": "NVIDIA RTX 3060 12 GB GDDR6 (simulasi)"},
    {"Komponen": "Storage", "Spesifikasi": "1 TB SSD NVMe M.2 PCIe Gen 4 x4"},
    {"Komponen": "Kecepatan baca/tulis", "Spesifikasi": "Baca 5.000 MB/s | Tulis 4.200 MB/s"},
]

HIERARKI_CACHE = [
    {
        "judul": "Cache L1",
        "isi": "Memori tercepat dan terkecil (384 KB total, 64 KB per core: 32 KB instruksi + 32 KB data) yang berada langsung di dalam tiap core CPU.",
    },
    {
        "judul": "Cache L2",
        "isi": "Memori berkapasitas 6 MB (1 MB per core) dengan latensi sedikit lebih tinggi dari L1 untuk menampung blok data sebelum mencapai RAM.",
    },
    {
        "judul": "Cache L3",
        "isi": "Memori cache 32 MB shared untuk seluruh core CPU guna mengurangi frekuensi akses ke RAM yang lebih lambat.",
    },
]

JALUR_IO = [
    {"Interconnection": "Memory Bus", "Fungsi": "Jalur data berkecepatan tinggi antara CPU dan modul RAM DDR5 untuk menyimpan batch dataset aktif."},
    {"Interconnection": "PCIe", "Fungsi": "Jalur serial berkecepatan tinggi yang menghubungkan CPU langsung ke GPU (PCIe 4.0 x16) dan SSD NVMe (PCIe 4.0 x4)."},
    {"Interconnection": "SATA", "Fungsi": "Antarmuka melalui chipset untuk penyimpanan sekunder berkapasitas besar seperti arsip dataset."},
    {"Interconnection": "USB", "Fungsi": "Menghubungkan perangkat input, periferal eksternal, dan media salin dataset portabel melalui chipset."},
    {"Interconnection": "Ethernet", "Fungsi": "Antarmuka jaringan kabel melalui chipset untuk mengunduh dataset dan sinkronisasi repositori."},
]

# Tiga kandidat alternatif arsitektur workstation ML (harga dan kapasitas simulasi)
# Dipakai untuk membandingkan kelayakan spesifikasi minimum terhadap batas anggaran
ALTERNATIF = [
    {"Nama": "A - Hemat", "CPU": "Ryzen 5 7600", "Core": 6, "RAM (GB)": 16, "VRAM (GB)": 8, "Storage (GB)": 1000, "Biaya": 16_800_000},
    {"Nama": "B - Seimbang", "CPU": "Ryzen 9 7900", "Core": 12, "RAM (GB)": 32, "VRAM (GB)": 12, "Storage (GB)": 2000, "Biaya": 23_400_000},
    {"Nama": "C - Performa", "CPU": "Ryzen 9 7950X", "Core": 16, "RAM (GB)": 64, "VRAM (GB)": 16, "Storage (GB)": 2000, "Biaya": 32_900_000},
]

# Penjelasan penyebab, dampak, dan rekomendasi dalam konteks Machine Learning
KETERANGAN = {
    "CPU": {
        "penyebab": "Preprocessing dan augmentasi data berjalan di CPU ditambah banyak worker data loader.",
        "dampak": "GPU menunggu data sehingga proses training melambat.",
        "rekomendasi": "Tambah core CPU, tambah jumlah worker data loader, dan pindahkan augmentasi data ke GPU.",
    },
    "RAM": {
        "penyebab": "Dataset dan batch dimuat penuh ke memori utama.",
        "dampak": "Sistem melakukan paging ke SSD, waktu epoch melambat, dan berisiko out-of-memory.",
        "rekomendasi": "Gunakan RAM minimal 32 GB DDR5 dual-channel atau terapkan streaming dataset.",
    },
    "Storage I/O": {
        "penyebab": "Dataset berukuran besar dibaca berulang pada setiap epoch.",
        "dampak": "Proses loading data menjadi lama dan GPU banyak menganggur.",
        "rekomendasi": "Gunakan SSD NVMe Gen 4 dan lakukan cache dataset di RAM.",
    },
    "GPU": {
        "penyebab": "Ukuran model dan batch mendekati batas kapasitas VRAM.",
        "dampak": "Risiko out-of-memory saat training berlangsung.",
        "rekomendasi": "Aktifkan mixed precision (FP16), kecilkan ukuran batch, atau pilih GPU dengan VRAM lebih besar.",
    },
}

DAFTAR_MENU = [
    ("Dashboard", ":material/dashboard:"),
    ("Kebutuhan Sistem", ":material/tune:"),
    ("Spesifikasi Hardware", ":material/memory:"),
    ("I/O dan Interconnection", ":material/hub:"),
    ("Analisis Performa", ":material/bar_chart:"),
    ("Bottleneck", ":material/speed:"),
    ("Alternatif Arsitektur", ":material/compare_arrows:"),
    ("Rekomendasi", ":material/verified:"),
    ("Akun Saya", ":material/person:"),
]

# Nama hari (weekday() Python: 0=Senin .. 6=Minggu) dan bulan dalam bahasa Indonesia
NAMA_HARI = {
    0: "Senin",
    1: "Selasa",
    2: "Rabu",
    3: "Kamis",
    4: "Jumat",
    5: "Sabtu",
    6: "Minggu",
}

NAMA_BULAN = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember",
}
