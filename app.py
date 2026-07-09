import streamlit as st
import json
import glob
import os
import re
from pathlib import Path

PASSWORD = "123456"
DATA_PATTERN = "noticias_politica_elperuano_*.json"

st.set_page_config(
    page_title="Resumen El Peruano",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .stApp {
        background: #f5f7fa;
    }

    .login-container {
        max-width: 400px;
        margin: 120px auto;
        padding: 48px 40px;
        background: white;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.08);
    }

    .login-container h1 {
        font-size: 24px;
        font-weight: 700;
        color: #1a1a2e;
        margin-bottom: 4px;
        text-align: center;
    }

    .login-container p {
        color: #6b7280;
        font-size: 14px;
        text-align: center;
        margin-bottom: 32px;
    }

    .login-container .logo {
        text-align: center;
        font-size: 48px;
        margin-bottom: 16px;
    }

    .header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 24px 40px;
        border-radius: 16px;
        margin-bottom: 32px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .header h1 {
        color: white;
        font-size: 22px;
        font-weight: 600;
        margin: 0;
    }

    .header span {
        color: rgba(255,255,255,0.6);
        font-size: 14px;
    }

    .date-selector {
        background: white;
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.04);
        margin-bottom: 24px;
    }

    .date-selector label {
        font-weight: 600;
        font-size: 14px;
        color: #374151;
    }

    .news-card {
        background: white;
        border-radius: 14px;
        padding: 20px 24px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        border-left: 4px solid #d4a853;
        transition: all 0.2s;
    }

    .news-card:hover {
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
        transform: translateY(-1px);
    }

    .news-card h3 {
        font-size: 16px;
        font-weight: 600;
        color: #1a1a2e;
        margin: 0 0 8px 0;
        line-height: 1.4;
    }

    .news-card .resumen {
        font-size: 14px;
        color: #6b7280;
        line-height: 1.6;
        margin: 0;
    }

    .news-card .url-link {
        display: inline-block;
        margin-top: 10px;
        font-size: 13px;
        color: #d4a853;
        text-decoration: none;
        font-weight: 500;
    }

    .news-card .url-link:hover {
        text-decoration: underline;
    }

    .stats-bar {
        display: flex;
        gap: 16px;
        margin-bottom: 24px;
    }

    .stat-item {
        background: white;
        padding: 16px 24px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        flex: 1;
    }

    .stat-item .num {
        font-size: 28px;
        font-weight: 700;
        color: #1a1a2e;
    }

    .stat-item .label {
        font-size: 13px;
        color: #9ca3af;
        font-weight: 500;
    }

    .expander-content {
        padding-top: 12px;
        border-top: 1px solid #f0f0f0;
        margin-top: 12px;
    }

    .stButton > button {
        background: #d4a853 !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 8px 24px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        transition: all 0.2s !important;
    }

    .stButton > button:hover {
        background: #c49a4a !important;
        transform: translateY(-1px);
    }

    .stTextInput > div > div > input {
        border-radius: 10px !important;
        border: 1px solid #e5e7eb !important;
        padding: 12px 16px !important;
        font-size: 15px !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: #d4a853 !important;
        box-shadow: 0 0 0 2px rgba(212,168,83,0.15) !important;
    }

    .stAlert {
        border-radius: 10px;
    }

    .error-msg {
        color: #ef4444;
        font-size: 13px;
        text-align: center;
        margin-top: 8px;
    }

    div[data-testid="stExpander"] {
        border: none !important;
        box-shadow: none !important;
    }

    div[data-testid="stExpander"] > details {
        border: none !important;
    }

    div[data-testid="stExpander"] summary {
        color: #d4a853;
        font-weight: 500;
        font-size: 13px;
    }

    footer { display: none; }

    @media (max-width: 768px) {
        .header { flex-direction: column; text-align: center; gap: 8px; }
        .login-container { margin: 60px 16px; padding: 32px 24px; }
        .stats-bar { flex-direction: column; }
    }
</style>
""", unsafe_allow_html=True)


def load_news_files():
    files = sorted(glob.glob(DATA_PATTERN), reverse=True)
    dates = {}
    for f in files:
        match = re.search(r"(\d{4}-\d{2}-\d{2})", f)
        if match:
            date = match.group(1)
            try:
                with open(f, "r", encoding="utf-8") as fh:
                    data = json.load(fh)
                normalized = []
                for item in data:
                    titular = item.get("titular") or item.get("titulo", "")
                    resumen = item.get("resumen", "")
                    url = item.get("url", "")
                    normalized.append({"titular": titular, "resumen": resumen, "url": url})
                dates[date] = normalized
            except (json.JSONDecodeError, IOError):
                continue
    return dates


def render_login():
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<div class="logo">📰</div>', unsafe_allow_html=True)
    st.markdown("<h1>Resumen El Peruano</h1>", unsafe_allow_html=True)
    st.markdown("<p>Ingrese su clave para acceder al dashboard</p>", unsafe_allow_html=True)

    with st.form("login_form"):
        pwd = st.text_input("Clave de acceso", type="password", placeholder="••••••", label_visibility="collapsed")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button("Ingresar", use_container_width=True)

    if submitted:
        if pwd == PASSWORD:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.markdown('<p class="error-msg">Clave incorrecta. Intente nuevamente.</p>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


def render_dashboard(news_by_date):
    dates = sorted(news_by_date.keys(), reverse=True)

    st.markdown(f'''
    <div class="header">
        <div>
            <h1>📰 Resumen El Peruano</h1>
            <span>Noticias políticas extraídas del Diario Oficial</span>
        </div>
        <div>
            <span>{len(dates)} día(s) con cobertura</span>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('<div class="date-selector">', unsafe_allow_html=True)
    col1, col2 = st.columns([2, 3])
    with col1:
        selected_date = st.selectbox(
            "Seleccionar fecha",
            dates,
            format_func=lambda d: f"{d[8:10]}/{d[5:7]}/{d[:4]}",
        )
    with col2:
        st.markdown("")
    st.markdown('</div>', unsafe_allow_html=True)

    if selected_date:
        items = news_by_date[selected_date]
        total = len(items)

        st.markdown(f"""
        <div class="stats-bar">
            <div class="stat-item">
                <div class="num">{total}</div>
                <div class="label">Noticias del {selected_date[8:10]}/{selected_date[5:7]}/{selected_date[:4]}</div>
            </div>
            <div class="stat-item">
                <div class="num">{total}</div>
                <div class="label">Artículos disponibles</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        for i, item in enumerate(items):
            with st.container():
                url_html = ""
                if item.get("url"):
                    url_html = f'<a class="url-link" href="{item["url"]}" target="_blank">🔗 Ver en El Peruano →</a>'

                st.markdown(f"""
                <div class="news-card">
                    <h3>{i + 1}. {item["titular"]}</h3>
                </div>
                """, unsafe_allow_html=True)

                with st.expander("Ver resumen"):
                    st.markdown(
                        f'<div class="expander-content"><p class="resumen">{item["resumen"]}</p>{url_html}</div>',
                        unsafe_allow_html=True,
                    )

        st.markdown(f"<p style='color:#9ca3af;font-size:13px;margin-top:8px;'>Total: {total} noticia(s)</p>", unsafe_allow_html=True)


def main():
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    news_by_date = load_news_files()

    if not st.session_state["authenticated"]:
        render_login()
    else:
        render_dashboard(news_by_date)


if __name__ == "__main__":
    main()
