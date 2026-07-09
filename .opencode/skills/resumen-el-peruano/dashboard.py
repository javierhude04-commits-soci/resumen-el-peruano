import streamlit as st
import json
import glob
import os
import re
from datetime import datetime

st.set_page_config(
    page_title="Resumen El Peruano - Política",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PASSWORD = "huamandelgado"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Session state ──────────────────────────────────────────────
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "selected_date" not in st.session_state:
    st.session_state.selected_date = None

# ── Helpers ────────────────────────────────────────────────────
def load_news_files():
    pattern = os.path.join(BASE_DIR, "noticias_politica_elperuano_*.json")
    files = glob.glob(pattern)
    dates = []
    for f in files:
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f))
        if m:
            dates.append((m.group(1), f))
    dates.sort(key=lambda x: x[0], reverse=True)
    return dates

def load_news_for_date(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def format_date(date_str):
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    meses = [
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "setiembre", "octubre", "noviembre", "diciembre",
    ]
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    return f"{dias[dt.weekday()].capitalize()}, {dt.day} de {meses[dt.month - 1]} de {dt.year}"

# ── Login screen ───────────────────────────────────────────────
def login_screen():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:

        st.markdown(
            """
            <style>
            .login-container {
                margin-top: 2rem;
                padding: 3rem 2.5rem;
                border-radius: 20px;
                background: linear-gradient(145deg, #ffffff, #f5f7fa);
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.08), 0 8px 20px rgba(0, 0, 0, 0.06);
                border: 1px solid rgba(255, 255, 255, 0.6);
                backdrop-filter: blur(4px);
            }
            .login-title {
                font-size: 1.8rem;
                font-weight: 700;
                color: #1a1a2e;
                text-align: center;
                margin-bottom: 0.25rem;
                letter-spacing: -0.5px;
            }
            .login-subtitle {
                font-size: 0.95rem;
                color: #6b7280;
                text-align: center;
                margin-bottom: 2rem;
                font-weight: 400;
            }
            .login-icon {
                text-align: center;
                font-size: 3rem;
                margin-bottom: 0.5rem;
            }
            .stTextInput > div > div > input {
                border-radius: 12px;
                border: 1.5px solid #e5e7eb;
                padding: 0.75rem 1rem;
                font-size: 1rem;
                background: #fafbfc;
                transition: all 0.2s;
            }
            .stTextInput > div > div > input:focus {
                border-color: #1a1a2e;
                box-shadow: 0 0 0 3px rgba(26, 26, 46, 0.1);
                background: white;
            }
            .stButton > button {
                width: 100%;
                border-radius: 12px;
                padding: 0.7rem 1rem;
                font-weight: 600;
                font-size: 1rem;
                background: #1a1a2e;
                color: white;
                border: none;
                transition: all 0.2s;
                margin-top: 0.5rem;
            }
            .stButton > button:hover {
                background: #16213e;
                box-shadow: 0 4px 14px rgba(26, 26, 46, 0.25);
                transform: translateY(-1px);
            }
            .login-footer {
                text-align: center;
                font-size: 0.75rem;
                color: #9ca3af;
                margin-top: 1.5rem;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.markdown('<div class="login-icon">📰</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="login-title">Resumen El Peruano</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="login-subtitle">Noticias políticas · Acceso restringido</div>',
            unsafe_allow_html=True,
        )

        password = st.text_input(
            "Clave de acceso",
            type="password",
            placeholder="Ingrese su clave",
            label_visibility="collapsed",
        )

        if st.button("Ingresar", use_container_width=True):
            if password == PASSWORD:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Clave incorrecta. Intente nuevamente.")

        st.markdown(
            '<div class="login-footer">Acceso autorizado · El Peruano · Política</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ── Dashboard ──────────────────────────────────────────────────
def dashboard():
    news_files = load_news_files()

    if not news_files:
        st.warning(
            "No se encontraron archivos de noticias. "
            "Ejecute primero el skill de extracción."
        )
        return

    # ── Header ──
    st.markdown(
        """
        <style>
        .header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1.25rem 0 0.5rem 0;
            border-bottom: 1.5px solid #f0f0f0;
            margin-bottom: 1.75rem;
        }
        .header-left {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        .header-icon {
            font-size: 2rem;
        }
        .header-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1a1a2e;
            letter-spacing: -0.3px;
            margin: 0;
        }
        .header-meta {
            font-size: 0.8rem;
            color: #9ca3af;
            font-weight: 400;
        }
        .header-right {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        .stDateInput > div > div > input {
            border-radius: 10px;
            border: 1.5px solid #e5e7eb;
            padding: 0.4rem 0.75rem;
            font-size: 0.9rem;
            background: #fafbfc;
        }
        .logout-btn {
            background: none;
            border: 1.5px solid #e5e7eb;
            border-radius: 10px;
            padding: 0.4rem 1rem;
            font-size: 0.85rem;
            color: #6b7280;
            cursor: pointer;
            transition: all 0.2s;
        }
        .logout-btn:hover {
            border-color: #ef4444;
            color: #ef4444;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    col_h1, col_h2 = st.columns([3, 1])
    with col_h1:
        st.markdown(
            '<div class="header"><div class="header-left">'
            '<span class="header-icon">📰</span>'
            '<div><div class="header-title">Resumen El Peruano</div>'
            '<div class="header-meta">Noticias políticas</div></div></div>',
            unsafe_allow_html=True,
        )
    with col_h2:
        st.markdown('<div class="header-right">', unsafe_allow_html=True)
        if st.button("Cerrar sesión", type="secondary", use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()
        st.markdown("</div></div>", unsafe_allow_html=True)

    # ── Date selector ──
    available_dates = [d[0] for d in news_files]
    date_map = {d[0]: d[1] for d in news_files}

    default_idx = 0
    if st.session_state.selected_date and st.session_state.selected_date in available_dates:
        default_idx = available_dates.index(st.session_state.selected_date)

    selected = st.selectbox(
        "Seleccionar fecha",
        options=available_dates,
        index=default_idx,
        format_func=format_date,
        label_visibility="collapsed",
    )
    st.session_state.selected_date = selected

    # ── News cards ──
    news = load_news_for_date(date_map[selected])

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 16px;
            padding: 1.5rem 2rem;
            margin: 1.25rem 0 1.75rem 0;
            color: white;
            display: flex;
            align-items: center;
            justify-content: space-between;
        ">
            <div>
                <div style="font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1.5px; opacity: 0.7; margin-bottom: 0.25rem;">
                    Edición
                </div>
                <div style="font-size: 1.25rem; font-weight: 600;">
                    {format_date(selected)}
                </div>
            </div>
            <div style="
                background: rgba(255,255,255,0.12);
                border-radius: 10px;
                padding: 0.4rem 1rem;
                font-size: 0.85rem;
                font-weight: 500;
            ">
                {len(news)} noticias
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Divider
    st.markdown(
        '<div style="margin-bottom: 1.25rem; font-size: 0.85rem; color: #6b7280; font-weight: 500; letter-spacing: 0.5px; text-transform: uppercase;">'
        "Titulares del día</div>",
        unsafe_allow_html=True,
    )

    for i, item in enumerate(news, 1):
        with st.container():
            col1, col2 = st.columns([0.05, 0.95])
            with col1:
                st.markdown(
                    f"""
                    <div style="
                        width: 32px; height: 32px;
                        background: #1a1a2e;
                        color: white;
                        border-radius: 10px;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        font-size: 0.8rem;
                        font-weight: 600;
                        margin-top: 0.25rem;
                    ">{i}</div>
                    """,
                    unsafe_allow_html=True,
                )
            with col2:
                with st.expander(item["titular"], expanded=False):
                    st.markdown(
                        f"""
                        <div style="
                            background: #f8f9fb;
                            border-radius: 12px;
                            padding: 1.25rem 1.5rem;
                            margin: 0.25rem 0 0.5rem 0;
                            border-left: 3px solid #1a1a2e;
                            line-height: 1.6;
                            color: #374151;
                            font-size: 0.95rem;
                        ">
                            {item["resumen"]}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    # ── Footer ──
    st.markdown(
        """
        <div style="
            text-align: center;
            padding: 2.5rem 0 1rem 0;
            font-size: 0.75rem;
            color: #d1d5db;
            border-top: 1px solid #f3f4f6;
            margin-top: 2rem;
        ">
            Datos extraídos del Diario Oficial El Peruano y fuentes complementarias
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Router ─────────────────────────────────────────────────────
if not st.session_state.authenticated:
    login_screen()
else:
    dashboard()
