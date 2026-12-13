# ==============================================================================
# halaman/akun_saya.py - Profil akun, kelola anggota kelompok, dan keluar.
# ==============================================================================

import streamlit as st

from autentikasi import keluar
from data import AKUN, KELOMPOK_DEFAULT, MAKS_ANGGOTA, MAKS_KARAKTER_ANGGOTA
from komponen import render_kartu_putih
from logika import escape_html, inisial_nama, teks_kelompok


def validasi_dan_tambah_anggota(nama, nim, kelas, jurusan):
    """Memvalidasi input dan menambahkan anggota kelompok ke st.session_state."""
    # Rapikan spasi pinggir seluruh isian sebelum diperiksa
    bersih = {
        "nama": nama.strip(),
        "nim": nim.strip(),
        "kelas": kelas.strip(),
        "jurusan": jurusan.strip(),
    }

    # Pastikan tidak ada kolom kosong
    if not all(bersih.values()):
        return False, "Semua kolom (Nama, NIM, Kelas, Jurusan) wajib diisi."

    # Batasi panjang karakter setiap kolom agar tampilan tetap rapi
    for kunci, nilai in bersih.items():
        if len(nilai) > MAKS_KARAKTER_ANGGOTA:
            return False, f"Kolom {kunci.capitalize()} maksimal {MAKS_KARAKTER_ANGGOTA} karakter."

    daftar = st.session_state.get("anggota", [])

    # Batasi jumlah anggota tambahan sesuai MAKS_ANGGOTA
    if len(daftar) >= MAKS_ANGGOTA:
        return False, f"Jumlah anggota tambahan maksimal {MAKS_ANGGOTA} orang."

    # Tolak NIM duplikat terhadap akun utama maupun anggota yang sudah terdaftar
    nim_ada = {item["nim"].lower() for item in daftar}
    if bersih["nim"].lower() == AKUN["nim"].lower() or bersih["nim"].lower() in nim_ada:
        return False, "NIM sudah terdaftar pada akun utama atau daftar anggota."

    daftar.append(bersih)
    st.session_state["anggota"] = daftar
    return True, "Anggota berhasil ditambahkan."


def tampil():
    """Menampilkan halaman Akun Saya beserta formulir dan daftar anggota kelompok."""
    if "anggota" not in st.session_state:
        st.session_state["anggota"] = []

    daftar_anggota = st.session_state["anggota"]
    kelompok_teks = escape_html(teks_kelompok(daftar_anggota))

    render_kartu_putih(
        f"""
        <div style="display:flex;align-items:center;gap:14px;padding-bottom:16px;border-bottom:1px solid var(--row-divider);margin-bottom:18px;">
            <div style="
                width:52px;height:52px;border-radius:50%;
                background:var(--accent);color:#FFFFFF;
                display:flex;align-items:center;justify-content:center;
                font-weight:700;font-size:1.15rem;flex-shrink:0;
            ">{inisial_nama(AKUN['nama'])}</div>
            <div>
                <div style="font-size:1.2rem;font-weight:700;color:var(--text-main);">Akun Saya</div>
                <div class="teks-isi" style="color:var(--text-muted);">{AKUN['jurusan']} | {AKUN['universitas']}</div>
            </div>
        </div>
        <div style="margin-bottom:14px;">
            <div style="font-size:13px;color:var(--text-muted);">Nama</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{AKUN['nama']}</div>
        </div>
        <div style="margin-bottom:14px;">
            <div style="font-size:13px;color:var(--text-muted);">NIM</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{AKUN['nim']}</div>
        </div>
        <div style="margin-bottom:14px;">
            <div style="font-size:13px;color:var(--text-muted);">Kelas</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{AKUN['kelas']}</div>
        </div>
        <div style="margin-bottom:14px;">
            <div style="font-size:13px;color:var(--text-muted);">Jurusan</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{AKUN['jurusan']}</div>
        </div>
        <div style="margin-bottom:18px;">
            <div style="font-size:13px;color:var(--text-muted);">Kelompok</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{kelompok_teks}</div>
        </div>
        <hr style="border:none;border-top:1px solid var(--row-divider);margin:14px 0;">
        <div class="teks-isi" style="color:var(--text-muted);">{AKUN['jurusan']} | {AKUN['universitas']}</div>
        """,
        style_ekstra="width:100%;max-width:760px;",
    )

    # Tampilkan pesan sukses dari penambahan sebelumnya setelah rerun
    pesan_sukses = st.session_state.pop("pesan_sukses_anggota", None)
    if pesan_sukses:
        st.success(pesan_sukses)

    # Formulir tambah anggota kelompok
    with st.container(key="kartu_form_anggota"):
        st.markdown('<div class="kartu-judul">Tambah anggota kelompok</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="kartu-sub">Tambahkan anggota kelompok selain akun utama (maksimal {MAKS_ANGGOTA} anggota).</div>',
            unsafe_allow_html=True,
        )
        with st.form("form_tambah_anggota", clear_on_submit=True):
            col1, col2 = st.columns(2, gap="small")
            with col1:
                in_nama = st.text_input("Nama", placeholder="Masukkan nama anggota", key="anggota_nama")
                in_kelas = st.text_input("Kelas", placeholder="Masukkan kelas anggota", key="anggota_kelas")
            with col2:
                in_nim = st.text_input("NIM", placeholder="Masukkan NIM anggota", key="anggota_nim")
                in_jurusan = st.text_input("Jurusan", placeholder="Masukkan jurusan anggota", key="anggota_jurusan")
            disubmit = st.form_submit_button("Tambahkan", type="primary")

        if disubmit:
            berhasil, pesan = validasi_dan_tambah_anggota(in_nama, in_nim, in_kelas, in_jurusan)
            if berhasil:
                st.session_state["pesan_sukses_anggota"] = pesan
                st.rerun()
            else:
                st.error(pesan)

    # Kartu daftar anggota kelompok
    with st.container(key="kartu_daftar_anggota"):
        st.markdown('<div class="kartu-judul">Daftar anggota kelompok</div>', unsafe_allow_html=True)
        if not daftar_anggota:
            st.write(f"Belum ada anggota tambahan. Kelompok: {KELOMPOK_DEFAULT}.")
        else:
            tabel_anggota = [
                {
                    "No": idx + 1,
                    "Nama": a["nama"],
                    "NIM": a["nim"],
                    "Kelas": a["kelas"],
                    "Jurusan": a["jurusan"],
                }
                for idx, a in enumerate(daftar_anggota)
            ]
            st.table(tabel_anggota)

            st.caption("Hapus baris anggota tertentu atau kosongkan seluruh daftar:")
            for idx, a in enumerate(daftar_anggota):
                col_teks, col_hapus = st.columns([4.0, 1.0], gap="small", vertical_alignment="center")
                with col_teks:
                    st.markdown(
                        f"**{idx + 1}. {escape_html(a['nama'])}** ({escape_html(a['nim'])}) — "
                        f"{escape_html(a['kelas'])} | {escape_html(a['jurusan'])}",
                        unsafe_allow_html=True,
                    )
                with col_hapus:
                    if st.button("Hapus", key=f"hapus_anggota_{idx}", use_container_width=True):
                        st.session_state["anggota"].pop(idx)
                        st.rerun()

            if st.button("Kosongkan daftar", key="btn_kosongkan_anggota"):
                st.session_state["anggota"] = []
                st.rerun()

    if st.button("Keluar", icon=":material/logout:", type="primary", key="btn_keluar"):
        keluar()
