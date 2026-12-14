"""Cinema Ticket Booking System - Streamlit entry point.

Run with:  streamlit run app.py

app.py only handles page set-up, the dark cinema theme, sidebar navigation and the
Home page. All features live in the modules/ folder. To add a page, write a
``render_...`` function in its module and add one line to ``PAGES`` below.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from modules.movie_management import MovieManager, render_movie_management
from utils.file_handler import DataFileError, ensure_data_files
from utils.helpers import format_price, render_stat_cards, show_flash, show_table

st.set_page_config(page_title="CineBook | Cinema Ticket Booking", page_icon="🎬", layout="wide")

THEME_CSS = """
.stApp { background: radial-gradient(circle at top, #1a1020 0%, #0b0b12 55%); }
[data-testid="stSidebar"] { background: #0f0f18; border-right: 1px solid #2a2a3a; }
.brand { font-size: 1.7rem; font-weight: 800; color: #f5c518; letter-spacing: 1px; }
.brand-sub { color: #9a9ab0; font-size: .85rem; margin-bottom: 1rem; }
.hero { padding: 1.6rem 1.8rem; border-radius: 16px; margin-bottom: 1.2rem;
        background: linear-gradient(135deg, #2b0a12 0%, #14141f 60%); border: 1px solid #3a2530; }
.hero h1 { margin: 0; color: #f5c518; font-size: 2rem; }
.hero p { margin: .4rem 0 0; color: #c9c9d6; }
.stat-card { background: linear-gradient(160deg, #1b1b29, #12121b); border: 1px solid #2e2e42;
             border-left: 4px solid #e50914; border-radius: 12px; padding: 1rem 1.2rem; margin-bottom: 1rem; }
.stat-label { color: #9a9ab0; font-size: .78rem; text-transform: uppercase; letter-spacing: 1px; }
.stat-value { color: #f5c518; font-size: 1.8rem; font-weight: 700; line-height: 1.3; }
.stat-hint { color: #7d7d92; font-size: .8rem; }
.stButton > button, .stFormSubmitButton > button { border-radius: 8px; font-weight: 600; }
button[data-baseweb="tab"] { font-size: 1rem; }
@media (max-width: 768px) { .hero h1 { font-size: 1.5rem; } .stat-value { font-size: 1.4rem; } }
"""


def render_home():
    st.markdown(
        '<div class="hero"><h1>🎬 Cinema Ticket Booking System</h1>'
        "<p>Manage your movie catalogue from one place.</p></div>",
        unsafe_allow_html=True,
    )
    movie_manager = MovieManager()
    stats = movie_manager.get_statistics()
    has_movies = stats["total"] > 0
    render_stat_cards([
        ("Movies", stats["total"], "in the catalogue"),
        ("Genres", stats["genres"], "different genres"),
        ("Avg. Ticket Price", format_price(stats["average_price"]) if has_movies else "—", "per ticket"),
    ])

    st.subheader("Recently added movies")
    recent = list(reversed(movie_manager.get_all_movies()))[:5]
    show_table(
        [{"Movie ID": m.movie_id, "Movie Name": m.name, "Genre": m.genre,
          "Language": m.language, "Ticket Price": format_price(m.ticket_price)} for m in recent],
        "No movies yet. Open 'Movie Management' in the sidebar to add your first movie.",
    )


PAGES = {
    "🏠 Home": render_home,
    "🎞️ Movie Management": render_movie_management,
}


def main():
    st.markdown("<style>" + THEME_CSS + "</style>", unsafe_allow_html=True)
    try:
        ensure_data_files()
    except DataFileError as exc:
        st.error(f"Data storage problem: {exc}")
        st.stop()

    with st.sidebar:
        st.markdown('<div class="brand">🎬 CineBook</div>'
                    '<div class="brand-sub">Cinema Ticket Booking System</div>', unsafe_allow_html=True)
        choice = st.radio("Navigation", list(PAGES), label_visibility="collapsed", key="nav_choice")
        st.divider()
        st.caption("Week 1 build · Movie Management")

    show_flash()
    PAGES[choice]()


main()
