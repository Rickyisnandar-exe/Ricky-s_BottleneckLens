# Computer Architecture Analyzer - Komputer Machine Learning

Project Akhir Arsitektur dan Organisasi Komputer, Teknik Informatika S-1, Universitas Pamulang.

**Nama:** (isi)  
**NIM:** (isi)  
**Kelas:** (isi)  
**Kelompok:** Mandiri

## Deskripsi
Aplikasi Streamlit untuk menganalisis kebutuhan workstation Machine Learning: spesifikasi hardware, I/O, deteksi bottleneck, alternatif arsitektur, dan rekomendasi sesuai anggaran. Seluruh angka adalah data simulasi.

## Instalasi
```
pip install -r requirements.txt
```

## Menjalankan
```
python -m streamlit run app.py
```

## Fitur
Dashboard, Kebutuhan Sistem, Spesifikasi Hardware, I/O dan Interconnection, Analisis Performa, Bottleneck, Alternatif Arsitektur, Rekomendasi.

## Klasifikasi
0-69% Normal, 70-84% Warning, 85-100% Critical (indikasi potensi bottleneck, bukan bukti pasti).

## Skenario uji
Ringan, Sedang, Berat (lihat menu Bottleneck), plus mode Custom lewat slider.
