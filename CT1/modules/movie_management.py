"""Movie Management module (Week 1).

This file has two clearly separated parts:

1. ``MovieManager``  - business logic (CRUD, search, validation, JSON storage).
                       It never calls Streamlit, so it can be tested on its own and
                       reused by the Ticket Booking module in Week 3.
2. ``render_*``      - Streamlit user-interface functions that only call the manager.
"""

import streamlit as st

from classes.movie import Movie
from utils import file_handler as fh
from utils.file_handler import DataFileError
from utils.helpers import (
    CURRENCY_SYMBOL,
    clean_text,
    format_duration,
    format_price,
    render_stat_cards,
    set_flash,
    show_table,
)

GENRES = [
    "Action", "Adventure", "Animation", "Biography", "Comedy", "Crime",
    "Documentary", "Drama", "Family", "Fantasy", "Horror", "Musical",
    "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western",
]


# =============================================================================
# 1. BUSINESS LOGIC
# =============================================================================
class MovieManager:
    """Create, read, update, delete and search movies stored in movies.json."""

    ID_KEY = "movie_id"

    def __init__(self, filename=None):
        self._filename = filename or fh.MOVIES_FILE

    # ------------------------------------------------------------------ reads
    def _load(self):
        """Return (valid movies, number of unreadable records)."""
        movies, invalid = [], 0
        for record in fh.load_records(self._filename):
            try:
                movies.append(Movie.from_dict(record))
            except ValueError:
                invalid += 1
        return movies, invalid

    def get_all_movies(self):
        return self._load()[0]

    def get_invalid_record_count(self):
        """Records in movies.json that fail validation (e.g. edited by hand)."""
        return self._load()[1]

    def get_movie_by_id(self, movie_id):
        wanted = clean_text(movie_id).upper()
        for movie in self.get_all_movies():
            if movie.movie_id == wanted:
                return movie
        return None

    def movie_exists(self, movie_id):
        return self.get_movie_by_id(movie_id) is not None

    def search_movies(self, query="", genre=None):
        """Case-insensitive search on ID, name, genre and language."""
        movies = self.get_all_movies()
        if genre:
            movies = [m for m in movies if m.genre.casefold() == genre.casefold()]
        text = clean_text(query).casefold()
        if text:
            movies = [
                m for m in movies
                if any(text in field.casefold() for field in (m.movie_id, m.name, m.genre, m.language))
            ]
        return movies

    def get_genres(self):
        unique = {m.genre.casefold(): m.genre for m in self.get_all_movies()}
        return sorted(unique.values(), key=str.casefold)

    def get_statistics(self):
        movies = self.get_all_movies()
        total = len(movies)
        return {
            "total": total,
            "average_rating": sum(m.rating for m in movies) / total if total else 0.0,
            "average_price": sum(m.ticket_price for m in movies) / total if total else 0.0,
            "genres": len({m.genre.casefold() for m in movies}),
        }

    # ----------------------------------------------------------------- writes
    def _ensure_not_duplicate(self, movie, records):
        for record in records:
            if record.get(self.ID_KEY) == movie.movie_id:
                continue
            same_name = clean_text(record.get("name")).casefold() == movie.name.casefold()
            same_language = clean_text(record.get("language")).casefold() == movie.language.casefold()
            if same_name and same_language:
                raise ValueError(
                    f"'{movie.name}' in {movie.language} already exists ({record.get(self.ID_KEY)})."
                )

    def add_movie(self, name, genre, duration, language, rating, ticket_price, description):
        """Validate and save a new movie with an auto-generated ID. Returns the Movie."""
        records = fh.load_records(self._filename)
        new_id = fh.generate_next_id(Movie.ID_PREFIX, records, self.ID_KEY)
        movie = Movie(new_id, name, genre, duration, language, rating, ticket_price, description)
        self._ensure_not_duplicate(movie, records)
        fh.add_record(self._filename, movie.to_dict(), self.ID_KEY)
        return movie

    def update_movie(self, movie_id, name, genre, duration, language, rating, ticket_price, description):
        """Replace the details of an existing movie. The ID cannot change."""
        movie_id = clean_text(movie_id).upper()
        records = fh.load_records(self._filename)
        if not any(r.get(self.ID_KEY) == movie_id for r in records):
            raise ValueError(f"Movie {movie_id} was not found.")
        updated = Movie(movie_id, name, genre, duration, language, rating, ticket_price, description)
        self._ensure_not_duplicate(updated, records)
        fh.update_record(self._filename, self.ID_KEY, movie_id, updated.to_dict())
        return updated

    def delete_movie(self, movie_id):
        """Delete a movie. Refused if bookings already use it. Returns the deleted Movie."""
        movie = self.get_movie_by_id(movie_id)
        if movie is None:
            raise ValueError(f"Movie {clean_text(movie_id).upper()} was not found.")
        if fh.count_references(fh.BOOKINGS_FILE, "movie_id", movie.movie_id):
            raise ValueError(
                f"'{movie.name}' cannot be deleted because it has existing bookings."
            )
        fh.delete_record(self._filename, self.ID_KEY, movie.movie_id)
        return movie


# =============================================================================
# 2. STREAMLIT USER INTERFACE
# =============================================================================
def _movie_row(movie):
    return {
        "Movie ID": movie.movie_id,
        "Movie Name": movie.name,
        "Genre": movie.genre,
        "Duration": format_duration(movie.duration),
        "Language": movie.language,
        "Rating": f"{movie.rating:.1f} / 10",
        "Ticket Price": format_price(movie.ticket_price),
        "Description": movie.description,
    }


def _movie_label(movie):
    return f"{movie.movie_id} — {movie.name} ({movie.language})"


def render_movie_management():
    """Entry point used by app.py."""
    manager = MovieManager()
    st.header("🎞️ Movie Management")
    st.caption("Add, browse, update and remove the movies shown in your cinema.")

    invalid = manager.get_invalid_record_count()
    if invalid:
        st.warning(f"{invalid} record(s) in movies.json are invalid and are hidden from the list.")

    tabs = st.tabs(["📋 All Movies", "➕ Add Movie", "✏️ Update Movie", "🗑️ Delete Movie"])
    with tabs[0]:
        _render_movie_list(manager)
    with tabs[1]:
        _render_add_movie(manager)
    with tabs[2]:
        _render_update_movie(manager)
    with tabs[3]:
        _render_delete_movie(manager)


def _render_movie_list(manager):
    stats = manager.get_statistics()
    has_movies = stats["total"] > 0
    render_stat_cards([
        ("Total Movies", stats["total"], "in the catalogue"),
        ("Average Rating", f"{stats['average_rating']:.1f} / 10" if has_movies else "—", "across all movies"),
        ("Average Ticket Price", format_price(stats["average_price"]) if has_movies else "—", "per ticket"),
        ("Genres", stats["genres"], "different genres"),
    ])

    search_col, genre_col = st.columns([3, 1])
    query = search_col.text_input(
        "Search movies", placeholder="Search by ID, name, genre or language", key="mov_search"
    )
    genre = genre_col.selectbox("Genre", ["All genres"] + manager.get_genres(), key="mov_genre_filter")

    movies = manager.search_movies(query, None if genre == "All genres" else genre)
    st.caption(f"Showing {len(movies)} of {stats['total']} movies")
    show_table([_movie_row(m) for m in movies], "No movies found. Add one from the 'Add Movie' tab.")


def _render_add_movie(manager):
    version = st.session_state.get("mov_add_version", 0)
    with st.form(f"mov_add_form_{version}"):
        name = st.text_input("Movie Name *", max_chars=Movie.MAX_NAME_LENGTH, key=f"mov_add_name_{version}")
        col1, col2 = st.columns(2)
        genre = col1.selectbox("Genre *", GENRES, key=f"mov_add_genre_{version}")
        language = col2.text_input(
            "Language *", max_chars=Movie.MAX_LANGUAGE_LENGTH, placeholder="e.g. English",
            key=f"mov_add_language_{version}",
        )
        col3, col4, col5 = st.columns(3)
        duration = col3.number_input(
            "Duration (minutes) *", min_value=Movie.MIN_DURATION, max_value=Movie.MAX_DURATION,
            value=120, step=5, key=f"mov_add_duration_{version}",
        )
        rating = col4.number_input(
            "Rating (0 – 10) *", min_value=Movie.MIN_RATING, max_value=Movie.MAX_RATING,
            value=7.0, step=0.1, format="%.1f", key=f"mov_add_rating_{version}",
        )
        price = col5.number_input(
            f"Ticket Price ({CURRENCY_SYMBOL}) *", min_value=0.0, max_value=Movie.MAX_TICKET_PRICE,
            value=1000.0, step=50.0, format="%.2f", key=f"mov_add_price_{version}",
        )
        description = st.text_area(
            "Description *", max_chars=Movie.MAX_DESCRIPTION_LENGTH, height=120,
            key=f"mov_add_description_{version}",
        )
        submitted = st.form_submit_button("Add Movie", type="primary")

    if submitted:
        try:
            movie = manager.add_movie(name, genre, duration, language, rating, price, description)
        except (ValueError, DataFileError) as exc:
            st.error(str(exc))
        else:
            st.session_state["mov_add_version"] = version + 1
            set_flash("success", f"Movie '{movie.name}' was added with ID {movie.movie_id}.")
            st.rerun()


def _render_update_movie(manager):
    movies = manager.get_all_movies()
    if not movies:
        st.info("There are no movies to update yet.")
        return

    labels = {m.movie_id: _movie_label(m) for m in movies}
    selected_id = st.selectbox(
        "Select the movie to update", list(labels), format_func=labels.get, key="mov_update_select"
    )
    movie = manager.get_movie_by_id(selected_id)
    if movie is None:
        st.error("The selected movie no longer exists.")
        return

    version = st.session_state.get("mov_update_version", 0)
    suffix = f"{selected_id}_{version}"
    genre_options = GENRES if movie.genre in GENRES else GENRES + [movie.genre]

    with st.form(f"mov_update_form_{suffix}"):
        st.text_input("Movie ID (cannot be changed)", value=movie.movie_id, disabled=True,
                      key=f"mov_upd_id_{suffix}")
        name = st.text_input("Movie Name *", value=movie.name, max_chars=Movie.MAX_NAME_LENGTH,
                             key=f"mov_upd_name_{suffix}")
        col1, col2 = st.columns(2)
        genre = col1.selectbox("Genre *", genre_options, index=genre_options.index(movie.genre),
                               key=f"mov_upd_genre_{suffix}")
        language = col2.text_input("Language *", value=movie.language,
                                   max_chars=Movie.MAX_LANGUAGE_LENGTH, key=f"mov_upd_language_{suffix}")
        col3, col4, col5 = st.columns(3)
        duration = col3.number_input(
            "Duration (minutes) *", min_value=Movie.MIN_DURATION, max_value=Movie.MAX_DURATION,
            value=movie.duration, step=5, key=f"mov_upd_duration_{suffix}",
        )
        rating = col4.number_input(
            "Rating (0 – 10) *", min_value=Movie.MIN_RATING, max_value=Movie.MAX_RATING,
            value=float(movie.rating), step=0.1, format="%.1f", key=f"mov_upd_rating_{suffix}",
        )
        price = col5.number_input(
            f"Ticket Price ({CURRENCY_SYMBOL}) *", min_value=0.0, max_value=Movie.MAX_TICKET_PRICE,
            value=float(movie.ticket_price), step=50.0, format="%.2f", key=f"mov_upd_price_{suffix}",
        )
        description = st.text_area("Description *", value=movie.description,
                                   max_chars=Movie.MAX_DESCRIPTION_LENGTH, height=120,
                                   key=f"mov_upd_description_{suffix}")
        submitted = st.form_submit_button("Save Changes", type="primary")

    if submitted:
        try:
            updated = manager.update_movie(selected_id, name, genre, duration, language, rating,
                                           price, description)
        except (ValueError, DataFileError) as exc:
            st.error(str(exc))
        else:
            st.session_state["mov_update_version"] = version + 1
            set_flash("success", f"Movie '{updated.name}' ({updated.movie_id}) was updated.")
            st.rerun()


def _render_delete_movie(manager):
    movies = manager.get_all_movies()
    if not movies:
        st.info("There are no movies to delete.")
        return

    labels = {m.movie_id: _movie_label(m) for m in movies}
    selected_id = st.selectbox(
        "Select the movie to delete", list(labels), format_func=labels.get, key="mov_delete_select"
    )
    movie = manager.get_movie_by_id(selected_id)
    if movie is None:
        st.error("The selected movie no longer exists.")
        return

    show_table([_movie_row(movie)])
    st.warning("Deleting a movie is permanent and cannot be undone.")
    confirmed = st.checkbox("I understand and want to delete this movie.",
                            key=f"mov_delete_confirm_{selected_id}")
    if st.button("Delete Movie", type="primary", disabled=not confirmed, key="mov_delete_button"):
        try:
            deleted = manager.delete_movie(selected_id)
        except (ValueError, DataFileError) as exc:
            st.error(str(exc))
        else:
            set_flash("success", f"Movie '{deleted.name}' ({deleted.movie_id}) was deleted.")
            st.rerun()
