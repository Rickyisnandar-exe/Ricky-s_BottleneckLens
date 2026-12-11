# PRD - Computer Architecture Analyzer (Komputer Machine Learning)

## Tujuan
Aplikasi web Streamlit untuk menganalisis kebutuhan workstation Machine Learning, mendeteksi potensi bottleneck, membandingkan alternatif arsitektur, dan memberi rekomendasi sesuai anggaran.

## Studi kasus
Komputer Machine Learning (training deep learning: CPU menyiapkan data, RAM menyimpan data aktif, GPU menghitung, storage menyuplai dataset).

## Batasan
- Bahasa: Python. Library eksternal hanya `streamlit`.
- Dilarang: Pandas, NumPy, Psutil, Plotly, Flask, Django.
- Data simulasi/input manual. Tanpa database dan API.
- Identitas wajib: nama, NIM, kelas, anggota kelompok.

## Menu
1. Dashboard: metric, progress, bar chart, hasil analisis
2. Kebutuhan Sistem: tabel workload, anggaran, RAM/VRAM/storage/core minimum
3. Spesifikasi Hardware: CPU, core/thread, clock, cache L1/L2/L3, RAM, GPU, storage
4. I/O dan Interconnection: diagram graphviz + tabel (memory bus, PCIe, SATA, USB)
5. Analisis Performa: grafik + perbandingan 3 skenario
6. Bottleneck: deteksi dengan if/elif/else + penyebab, dampak, rekomendasi
7. Alternatif Arsitektur: 3 konfigurasi, tabel, grafik biaya
8. Rekomendasi: konfigurasi terpilih berdasarkan anggaran dan kebutuhan

## Aturan klasifikasi
- 0-69% Normal
- 70-84% Warning
- 85-100% Critical (indikasi potensi bottleneck, bukan bukti pasti)

## Skenario uji
| Skenario | CPU | RAM | Storage I/O | GPU (tambahan) |
|---|---|---|---|---|
| Ringan | 20% | 30% | 15% | 25% |
| Sedang | 65% | 75% | 50% | 70% |
| Berat | 95% | 90% | 88% | 97% |

## Kriteria selesai
Semua 8 menu berjalan, 3 skenario teruji, tidak ada import selain streamlit.
