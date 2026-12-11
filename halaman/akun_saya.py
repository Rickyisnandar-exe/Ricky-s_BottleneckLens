# ==============================================================================
# halaman/akun_saya.py - Profil akun mahasiswa dan tombol keluar.
# ==============================================================================

import streamlit as st

from autentikasi import keluar
from data import AKUN
from komponen import render_kartu_putih
from logika import inisial_nama


def tampil():
    """Menampilkan halaman Akun Saya."""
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
        <div style="margin-bottom:18px;">
            <div style="font-size:13px;color:var(--text-muted);">Jurusan</div>
            <div class="teks-isi" style="font-weight:700;color:var(--text-main);">{AKUN['jurusan']}</div>
        </div>
        <hr style="border:none;border-top:1px solid var(--row-divider);margin:14px 0;">
        <div class="teks-isi" style="color:var(--text-muted);">{AKUN['jurusan']} | {AKUN['universitas']}</div>
        """,
        style_ekstra="width:100%;max-width:760px;",
    )
    if st.button("Keluar", icon=":material/logout:", type="primary", key="btn_keluar"):
        keluar()
