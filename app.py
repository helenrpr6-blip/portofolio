"""Aplikasi utama E-CV (Digital CV) berbasis Streamlit untuk Helen Reksa Pratama R."""

import json
from pathlib import Path
import streamlit as st

from components.styles import load_css
from components.navigation import render_navigation
from components.home import render_home
from components.contact import render_contact
from components.skills import render_skills
from components.about import render_about
from components.education import render_education
from components.experience import render_experience
from components.projects import render_projects

DATA_PATH = Path(__file__).resolve().parent / "data" / "profile.json"


@st.cache_data
def load_profile(path: Path) -> dict:
    """Memuat data profil CV dari file JSON eksternal."""
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    """Titik masuk utama aplikasi Streamlit E-CV."""
    st.set_page_config(
        page_title="E-CV | Helen Reksa Pratama R.",
        page_icon="💼",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    load_css()

    if not DATA_PATH.is_file():
        st.error(f"File data profil tidak ditemukan: {DATA_PATH}")
        st.stop()

    profile = load_profile(DATA_PATH)

    # Navigasi ke 7 bagian (Home, About, Skills, Experience, Projects, Education, Contact)
    render_navigation(profile)

    # Garis kuning tipis di bagian atas halaman meniru CV cetak
    st.markdown('<div class="cv-accent-top" aria-hidden="true"></div>', unsafe_allow_html=True)

    # Tata letak 2 kolom di desktop; otomatis menumpuk vertikal (sidebar navy di atas) di mobile
    col_left, col_right = st.columns([1.05, 2.05], gap="small")

    with col_left:
        render_home(profile)
        render_contact(profile)
        render_skills(profile)

    with col_right:
        render_about(profile)
        render_education(profile)
        render_experience(profile)
        render_projects(profile)

    # Garis kuning tipis di bagian bawah halaman meniru CV cetak
    st.markdown('<div class="cv-accent-bottom" aria-hidden="true"></div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()

