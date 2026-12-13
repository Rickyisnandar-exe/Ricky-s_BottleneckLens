# ==============================================================================
# gaya.py - Mengelola variabel tema (Terang/Gelap) dan CSS responsif penuh.
# ==============================================================================

import streamlit as st


def muat_css(tema="terang", mode_auth=False):
    """Menyuntikkan variabel CSS tema terang/gelap serta breakpoint responsif."""
    if tema == "gelap":
        variabel_tema = """
            --bg-app: #121212;
            --bg-card: #1E1E1C;
            --bg-surface: #282825;
            --bg-table-head: #262623;
            --text-main: #F2F2F0;
            --text-muted: #A8A8A2;
            --border-subtle: #343430;
            --row-divider: #2E2E2A;
            --row-highlight: rgba(242, 85, 44, 0.16);
            --bar-base: #F2F2F0;
            --shadow-card: 0 6px 20px rgba(0, 0, 0, 0.35);
            --status-normal-bg: rgba(22, 163, 74, 0.16);
            --status-normal-text: #4ADE80;
            --status-normal-dot: #22C55E;
            --status-normal-border: #22C55E;
            --status-warning-bg: rgba(217, 119, 6, 0.18);
            --status-warning-text: #FBBF24;
            --status-warning-dot: #F59E0B;
            --status-warning-border: #F59E0B;
            --status-critical-bg: rgba(220, 38, 38, 0.18);
            --status-critical-text: #F87171;
            --status-critical-dot: #EF4444;
            --status-critical-border: #EF4444;
            --alert-text: #F2F2F0;
        """
    else:
        variabel_tema = """
            --bg-app: #EDEDED;
            --bg-card: #FFFFFF;
            --bg-surface: #F4F4F2;
            --bg-table-head: #F4F4F2;
            --text-main: #1A1A17;
            --text-muted: #6E6E68;
            --border-subtle: #DFDFDC;
            --row-divider: #EFEFEC;
            --row-highlight: #FFF4F0;
            --bar-base: #1A1A17;
            --shadow-card: 0 4px 16px rgba(0, 0, 0, 0.04);
            --status-normal-bg: #EEFBF3;
            --status-normal-text: #15803D;
            --status-normal-dot: #16A34A;
            --status-normal-border: #4ADE80;
            --status-warning-bg: #FEF7E0;
            --status-warning-text: #B45309;
            --status-warning-dot: #D97706;
            --status-warning-border: #FBBF24;
            --status-critical-bg: #FDECEC;
            --status-critical-text: #DC2626;
            --status-critical-dot: #DC2626;
            --status-critical-border: #F87171;
            --alert-text: #1A1A17;
        """

    css_sidebar = (
        '[data-testid="stSidebar"] { display: none !important; }'
        '[data-testid="collapsedControl"] { display: none !important; }'
        if mode_auth
        else """
        [data-testid="stSidebar"] {
            background-color: var(--bg-card) !important;
            border-right: 1px solid var(--border-subtle) !important;
        }
        [data-testid="stSidebarHeader"] {
            padding: 0.45rem 0.75rem 0 0.75rem !important;
            min-height: 2.2rem !important;
            height: 2.2rem !important;
        }
        [data-testid="stSidebarUserContent"] {
            padding-top: 0.35rem !important;
        }
        [data-testid="stSidebar"] > div:first-child {
            padding-top: 0.25rem;
        }
        .st-key-sidebar_top_bar [data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
            flex-direction: row !important;
            align-items: center !important;
            gap: 8px !important;
        }
        .st-key-sidebar_top_bar [data-testid="stColumn"] {
            width: auto !important;
            min-width: 0 !important;
        }
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] label p,
        [data-testid="stSidebar"] .stMarkdown p,
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
            color: var(--text-main) !important;
            font-size: 14px !important;
        }
        [data-testid="stSidebar"] hr {
            border-color: var(--border-subtle) !important;
        }
        """
    )

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        :root {{
            --accent: #F2552C;
            --accent-hover: #D94620;
            {variabel_tema}
        }}

        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            color: var(--text-main);
            font-size: 14px;
        }}
        .stApp {{
            background-color: var(--bg-app);
            color: var(--text-main);
            overflow-x: hidden;
        }}
        header[data-testid="stHeader"] {{
            background: transparent !important;
        }}
        .block-container {{
            width: 100% !important;
            max-width: 1200px !important;
            margin: 0 auto !important;
            padding-top: {"clamp(1rem, 3vw, 2.2rem)" if mode_auth else "clamp(0.9rem, 2vw, 1.5rem)"} !important;
            padding-left: clamp(0.75rem, 2.5vw, 2rem) !important;
            padding-right: clamp(0.75rem, 2.5vw, 2rem) !important;
            padding-bottom: 2rem !important;
            box-sizing: border-box !important;
        }}
        {css_sidebar}

        h1, h2, h3, h4, .stMarkdown p, .stMarkdown li {{
            color: var(--text-main);
        }}
        .stMarkdown p, .stMarkdown li, .teks-isi {{
            font-size: 14px;
            line-height: 1.55;
        }}
        .judul-utama {{
            font-size: clamp(1.4rem, 2.2vw, 2rem) !important;
            font-weight: 700 !important;
            line-height: 1.2 !important;
            margin: 0 0 4px 0 !important;
            color: var(--text-main) !important;
        }}
        [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{
            color: var(--text-muted) !important;
            font-size: 14px !important;
        }}

        /* Tombol utama oranye berbentuk pill */
        button[kind="primary"] {{
            background-color: var(--accent) !important;
            border: none !important;
            color: #FFFFFF !important;
            border-radius: 999px !important;
            font-weight: 600 !important;
            padding: 0.55rem 1.15rem !important;
            box-shadow: 0 4px 12px rgba(242, 85, 44, 0.24);
        }}
        button[kind="primary"]:hover {{
            background-color: var(--accent-hover) !important;
        }}
        button[kind="primary"] span,
        button[kind="primary"] p {{
            color: #FFFFFF !important;
        }}

        /* Tombol sekunder tema-aware */
        button[kind="secondary"] {{
            background-color: var(--bg-card) !important;
            color: var(--text-main) !important;
            border: 1px solid var(--border-subtle) !important;
            border-radius: 999px !important;
            font-weight: 500 !important;
        }}
        button[kind="secondary"]:hover {{
            background-color: var(--bg-surface) !important;
            border-color: var(--accent) !important;
        }}

        /* Input, number_input, selectbox agar terbaca di mode terang dan gelap */
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div {{
            border-radius: 10px !important;
            border-color: var(--border-subtle) !important;
            background-color: var(--bg-surface) !important;
            color: var(--text-main) !important;
        }}
        div[data-baseweb="input"] input,
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] div {{
            color: var(--text-main) !important;
            font-size: 14px;
        }}
        div[data-baseweb="input"] input::placeholder {{
            color: var(--text-muted) !important;
            opacity: 1 !important;
        }}
        button[data-testid="stNumberInputStepDown"],
        button[data-testid="stNumberInputStepUp"] {{
            background-color: var(--bg-surface) !important;
            color: var(--text-main) !important;
            border-color: var(--border-subtle) !important;
        }}
        div[data-baseweb="popover"],
        ul[data-baseweb="menu"],
        ul[role="listbox"] {{
            background-color: var(--bg-card) !important;
            color: var(--text-main) !important;
            border: 1px solid var(--border-subtle) !important;
        }}
        li[role="option"] {{
            color: var(--text-main) !important;
        }}
        li[role="option"]:hover {{
            background-color: var(--bg-surface) !important;
        }}
        .stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stSlider label p {{
            color: var(--text-main) !important;
            font-size: 14px;
            font-weight: 600;
        }}

        /* Expander agar mengikuti tema */
        [data-testid="stExpander"] {{
            background-color: var(--bg-card) !important;
            border: 1px solid var(--border-subtle) !important;
            border-radius: 14px !important;
        }}
        [data-testid="stExpander"] summary,
        [data-testid="stExpander"] summary p,
        [data-testid="stExpander"] svg {{
            color: var(--text-main) !important;
            fill: currentColor;
        }}
        [data-testid="stAlert"] p {{
            color: var(--alert-text) !important;
        }}

        /* Kartu pembungkus halaman Login & OTP */
        .st-key-auth_card {{
            background-color: var(--bg-card);
            border-radius: 22px;
            padding: 16px;
            box-shadow: var(--shadow-card);
            width: 100%;
            max-width: 940px;
            margin: 3vh auto 0 auto;
            border: 1px solid var(--border-subtle);
            box-sizing: border-box;
        }}
        .auth-panel-kiri {{
            background: radial-gradient(circle at 75% 78%, rgba(194, 65, 12, 0.72), rgba(124, 45, 18, 0.32) 44%, transparent 72%),
                        radial-gradient(circle at 85% 20%, rgba(154, 52, 18, 0.25), transparent 55%),
                        #120E0C;
            border-radius: 16px;
            padding: 28px;
            min-height: 440px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            color: #FFFFFF;
            box-sizing: border-box;
        }}
        .auth-mid {{
            margin: 28px 0;
        }}
        .auth-title {{
            font-size: clamp(1.35rem, 2.5vw, 2rem);
            font-weight: 700;
            line-height: 1.18;
            margin-bottom: 8px;
            color: #FFFFFF;
        }}
        .auth-heading {{
            font-size: clamp(1.35rem, 2.2vw, 1.75rem);
            font-weight: 700;
            margin: 0 0 4px 0;
            color: var(--text-main);
        }}
        .auth-spacer {{
            height: 36px;
        }}

        /* Navigasi sidebar: rata kiri di desktop & HP, ikon satu warna */
        .st-key-nav_sidebar button {{
            justify-content: flex-start !important;
            text-align: left !important;
            width: 100% !important;
            border-radius: 10px !important;
            padding: 0.52rem 0.9rem !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            margin-bottom: 2px !important;
            border: none !important;
        }}
        .st-key-nav_sidebar button > div,
        .st-key-nav_sidebar button [data-testid="stMarkdownContainer"] {{
            justify-content: flex-start !important;
            text-align: left !important;
            width: 100% !important;
            display: flex !important;
            align-items: center !important;
        }}
        .st-key-nav_sidebar button p {{
            text-align: left !important;
            margin: 0 !important;
            font-size: 14px !important;
        }}
        .st-key-nav_sidebar button[kind="secondary"] {{
            background-color: transparent !important;
            color: var(--text-muted) !important;
            box-shadow: none !important;
        }}
        .st-key-nav_sidebar button[kind="secondary"] [data-testid="stIconMaterial"] {{
            color: var(--text-muted) !important;
        }}
        .st-key-nav_sidebar button[kind="secondary"]:hover {{
            background-color: var(--bg-surface) !important;
            color: var(--text-main) !important;
        }}
        .st-key-nav_sidebar button[kind="secondary"]:hover [data-testid="stIconMaterial"] {{
            color: var(--text-main) !important;
        }}
        .st-key-nav_sidebar button[kind="primary"] {{
            background-color: var(--accent) !important;
            color: #FFFFFF !important;
            border-radius: 999px !important;
        }}
        .st-key-nav_sidebar button[kind="primary"] [data-testid="stIconMaterial"],
        .st-key-nav_sidebar button[kind="primary"] p {{
            color: #FFFFFF !important;
        }}

        /* Tombol Keluar di sidebar */
        .st-key-btn_keluar_sidebar button {{
            justify-content: flex-start !important;
            text-align: left !important;
            width: 100% !important;
            border-radius: 10px !important;
            color: var(--status-critical-text) !important;
            border-color: var(--border-subtle) !important;
            background-color: var(--bg-surface) !important;
        }}
        .st-key-btn_keluar_sidebar button > div {{
            justify-content: flex-start !important;
        }}

        /* Jam WIB dan kartu konten */
        .jam-card {{
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 10px;
            padding: 6px 10px;
            text-align: left;
            line-height: 1.25;
            width: 100%;
            box-sizing: border-box;
        }}
        .jam-waktu {{
            font-size: 14px;
            font-weight: 700;
            color: var(--text-main);
            font-variant-numeric: tabular-nums;
        }}
        .jam-tanggal {{
            font-size: 12px;
            color: var(--text-muted);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}

        .kartu, .st-key-kartu_bar_chart, .st-key-kartu_form_anggota, .st-key-kartu_daftar_anggota {{
            width: 100%;
            box-sizing: border-box;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 16px;
            padding: 20px 22px;
            box-shadow: var(--shadow-card);
            margin-bottom: 16px;
        }}
        .kartu-judul {{
            font-size: clamp(1.05rem, 1.5vw, 1.2rem);
            font-weight: 700;
            color: var(--text-main);
            margin: 0 0 4px 0;
        }}
        .kartu-sub {{
            font-size: 14px;
            color: var(--text-muted);
            margin: 0 0 14px 0;
        }}

        .banner-simulasi {{
            width: 100%;
            box-sizing: border-box;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 12px;
            padding: 10px 14px;
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 14px;
            color: var(--text-muted);
            margin-bottom: 18px;
        }}

        /* Grid responsif kartu & hasil analisis */
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
            gap: 12px;
            width: 100%;
        }}
        .hasil-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 10px;
            width: 100%;
        }}
        .grid-dua-kolom {{
            display: grid;
            grid-template-columns: 1.15fr 1fr;
            gap: 20px;
            align-items: end;
            width: 100%;
        }}
        .rekom-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(135px, 1fr));
            gap: 12px;
            width: 100%;
        }}

        .kpi-card {{
            width: 100%;
            box-sizing: border-box;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 16px;
            padding: 16px 18px;
            box-shadow: var(--shadow-card);
            height: 100%;
            color: var(--text-main);
        }}
        .kpi-card.critical {{
            background: var(--accent);
            border-color: var(--accent);
            color: #FFFFFF;
        }}
        .kpi-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 12px;
        }}
        .kpi-nilai {{
            font-size: clamp(1.6rem, 2.5vw, 2.15rem);
            font-weight: 700;
            line-height: 1.1;
            margin-bottom: 12px;
        }}
        .kpi-track {{
            width: 100%;
            height: 6px;
            border-radius: 999px;
            background: var(--border-subtle);
            overflow: hidden;
            margin-bottom: 10px;
        }}
        .kpi-card.critical .kpi-track {{
            background: rgba(255, 255, 255, 0.32);
        }}
        .kpi-fill {{
            height: 100%;
            border-radius: 999px;
            background: var(--bar-base);
        }}
        .kpi-card.critical .kpi-fill {{
            background: #FFFFFF;
        }}
        .kpi-ket {{
            font-size: 13px;
            color: var(--text-muted);
        }}
        .kpi-card.critical .kpi-ket {{
            color: rgba(255, 255, 255, 0.92);
        }}

        /* Grafik batang HTML/CSS responsif */
        .chart-wrap {{
            width: 100%;
            display: flex;
            align-items: flex-end;
            justify-content: space-around;
            padding: 16px 4px 6px 4px;
            border-bottom: 1px solid var(--border-subtle);
            gap: 6px;
            box-sizing: border-box;
        }}
        .chart-col {{
            flex: 1;
            min-width: 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
        }}
        .chart-bars {{
            height: 155px;
            display: flex;
            align-items: flex-end;
            justify-content: center;
            gap: clamp(3px, 0.8vw, 6px);
            width: 100%;
        }}
        .chart-bar {{
            width: clamp(10px, 2.2vw, 20px);
            border-radius: 6px 6px 2px 2px;
        }}
        .chart-label {{
            font-size: 12px;
            color: var(--text-muted);
            font-weight: 600;
            text-align: center;
            white-space: nowrap;
        }}

        /* Tabel responsif */
        .tabel-scroll {{
            width: 100%;
            overflow-x: auto;
            -webkit-overflow-scrolling: touch;
        }}
        .tabel-rbl {{
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
        }}
        .tabel-rbl th {{
            background: var(--bg-table-head);
            color: var(--text-muted);
            font-weight: 600;
            text-align: left;
            padding: 10px 12px;
            border-bottom: 1px solid var(--border-subtle);
            white-space: nowrap;
        }}
        .tabel-rbl td {{
            padding: 10px 12px;
            border-bottom: 1px solid var(--row-divider);
            color: var(--text-main);
            vertical-align: middle;
        }}
        .tabel-rbl tr.terpilih {{
            background: var(--row-highlight);
        }}
        [data-testid="stTable"] table {{
            width: 100%;
            color: var(--text-main) !important;
            background-color: var(--bg-card) !important;
        }}
        [data-testid="stTable"] th {{
            background-color: var(--bg-table-head) !important;
            color: var(--text-muted) !important;
            border-color: var(--border-subtle) !important;
        }}
        [data-testid="stTable"] td {{
            color: var(--text-main) !important;
            border-color: var(--row-divider) !important;
        }}

        .pill {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 13px;
            font-weight: 600;
            white-space: nowrap;
        }}
        .pill-dot {{
            width: 7px;
            height: 7px;
            border-radius: 50%;
            display: inline-block;
            flex-shrink: 0;
        }}

        .status-row {{
            width: 100%;
            box-sizing: border-box;
            border-radius: 12px;
            padding: 12px 16px;
            margin-bottom: 10px;
        }}
        .status-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 8px;
            font-weight: 600;
            font-size: 14px;
            flex-wrap: wrap;
        }}
        .status-detail {{
            margin-top: 10px;
            padding-left: 12px;
            border-left: 3px solid var(--border-subtle);
            font-size: 14px;
            color: var(--text-main);
            line-height: 1.55;
        }}

        /* Diagram topologi I/O: lebar 100%, dapat digeser horizontal */
        .io-wrap {{
            width: 100%;
            max-width: 100%;
            box-sizing: border-box;
            overflow-x: auto;
            -webkit-overflow-scrolling: touch;
            background: var(--bg-surface);
            border: 1px solid var(--border-subtle);
            border-radius: 14px;
            padding: 12px;
        }}
        [data-testid="stGraphVizChart"] {{
            max-width: 100%;
            overflow-x: auto;
        }}
        .io-canvas {{
            position: relative;
            width: 760px;
            height: 326px;
            margin: 0 auto;
        }}
        .io-node {{
            position: absolute;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border-radius: 12px;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            color: var(--text-main);
            font-weight: 700;
            font-size: 0.85rem;
            box-sizing: border-box;
            z-index: 2;
        }}
        .io-node-cpu {{
            background: #18181B;
            border-color: var(--border-subtle);
            color: #FFFFFF;
            border-radius: 14px;
        }}
        .io-node-gpu {{
            background: var(--accent);
            border-color: var(--accent);
            color: #FFFFFF;
        }}
        .io-node-small {{
            border-radius: 8px;
            font-size: 0.78rem;
            font-weight: 600;
        }}
        .io-pill {{
            position: absolute;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 999px;
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            color: var(--text-main);
            font-size: 0.68rem;
            font-weight: 600;
            z-index: 3;
            box-sizing: border-box;
        }}
        .io-pill-accent {{
            border-color: var(--accent);
            color: var(--accent);
        }}
        .io-line {{
            position: absolute;
            background: var(--bar-base);
            transform-origin: left center;
            z-index: 1;
        }}
        .io-line-accent {{
            background: var(--accent);
        }}
        .io-line-muted {{
            background: var(--text-muted);
        }}
        .io-line-nvme {{
            left: 345px;
            top: 176px;
            width: 173px;
            height: 2px;
            transform: rotate(160.4deg);
        }}
        .io-line-chipset {{
            left: 415px;
            top: 176px;
            width: 153px;
            height: 2px;
            transform: rotate(22.2deg);
        }}
        .io-line-sata {{
            left: 614px;
            top: 257px;
            width: 70px;
            height: 1.5px;
            transform: rotate(-39.2deg);
        }}
        .io-line-usb {{
            left: 614px;
            top: 257px;
            width: 54px;
            height: 1.5px;
        }}
        .io-line-net {{
            left: 614px;
            top: 257px;
            width: 70px;
            height: 1.5px;
            transform: rotate(39.2deg);
        }}

        /* ---------------- BREAKPOINT <= 1024px ---------------- */
        @media (max-width: 1024px) {{
            .block-container {{
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }}
            .kartu, .st-key-kartu_bar_chart, .st-key-kartu_form_anggota, .st-key-kartu_daftar_anggota {{
                padding: 16px 18px;
            }}
            .grid-dua-kolom {{
                gap: 14px;
            }}
        }}

        /* ---------------- BREAKPOINT <= 900px (area 2 kolom -> 1 kolom) ---------------- */
        @media (max-width: 900px) {{
            .grid-dua-kolom {{
                grid-template-columns: 1fr !important;
            }}
            [data-testid="stHorizontalBlock"]:not(.st-key-sidebar_top_bar [data-testid="stHorizontalBlock"]):not(.st-key-header_bar [data-testid="stHorizontalBlock"]) {{
                flex-direction: column !important;
                gap: 12px !important;
            }}
            [data-testid="stHorizontalBlock"]:not(.st-key-sidebar_top_bar [data-testid="stHorizontalBlock"]):not(.st-key-header_bar [data-testid="stHorizontalBlock"]) > [data-testid="stColumn"] {{
                width: 100% !important;
                flex: 1 1 100% !important;
                min-width: 100% !important;
            }}
        }}

        /* ---------------- BREAKPOINT <= 768px (HP / Tablet kecil) ---------------- */
        @media (max-width: 768px) {{
            html, body, [class*="css"], .stMarkdown p, .stMarkdown li, .teks-isi, .kartu-sub, .banner-simulasi, .tabel-rbl, .status-detail {{
                font-size: 15px !important;
            }}
            input, textarea, select,
            div[data-baseweb="input"] input,
            div[data-baseweb="select"] span,
            div[data-baseweb="select"] div,
            div[data-baseweb="select"] input {{
                font-size: 16px !important;
            }}
            .kpi-grid, .hasil-grid, .grid-dua-kolom {{
                grid-template-columns: 1fr !important;
            }}
            .st-key-header_bar [data-testid="stHorizontalBlock"] {{
                flex-direction: row !important;
                flex-wrap: wrap !important;
                align-items: center !important;
                gap: 8px !important;
            }}
            .st-key-header_bar [data-testid="stColumn"] {{
                width: auto !important;
                flex: 1 1 auto !important;
                min-width: 0 !important;
            }}
            .jam-detik {{
                display: none !important;
            }}
            .auth-panel-kiri {{
                min-height: 160px !important;
                padding: 16px 18px !important;
            }}
            .auth-mid {{
                margin: 10px 0 !important;
            }}
            .auth-spacer {{
                display: none !important;
            }}
        }}

        /* ---------------- BREAKPOINT <= 480px (HP kecil 390/360px) ---------------- */
        @media (max-width: 480px) {{
            .block-container {{
                padding-left: 0.65rem !important;
                padding-right: 0.65rem !important;
            }}
            .kartu, .st-key-kartu_bar_chart, .st-key-kartu_form_anggota, .st-key-kartu_daftar_anggota {{
                padding: 14px !important;
                border-radius: 14px !important;
            }}
            .kpi-card {{
                padding: 14px !important;
            }}
            .stButton > button,
            .st-key-nav_sidebar button,
            .st-key-btn_keluar_sidebar button {{
                min-height: 44px !important;
            }}
            .chart-label {{
                font-size: 11px !important;
                transform: rotate(-22deg);
                transform-origin: center top;
                display: inline-block;
                padding-top: 4px;
            }}
            .chart-wrap {{
                padding-bottom: 18px !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
