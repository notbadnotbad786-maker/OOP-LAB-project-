# 🎬 Cinema Ticket Booking System

University project built with **Python, OOP, file handling, Streamlit and JSON storage**.
No SQL or external database is used.

## Status: Week 1 – Movie Management System ✅

| Week | Feature | Status |
|------|---------|--------|
| 1 | Movie Management | ✅ Done |
| 2 | Customer Management | ⏳ Next |
| 3 | Ticket Booking and Seat Selection | ⏳ |
| 4 | Integration, Testing, Final Project | ⏳ |

## Features completed (Week 1)
- Add a movie (auto-generated unique ID: `MOV-001`, `MOV-002`, ...)
- Display all movies in a table with dashboard cards
- Search movies by ID, name, genre or language, plus a genre filter
- Update movie details (the ID can never change)
- Delete a movie (with confirmation; blocked if bookings use it)
- Input validation on every field, duplicate-movie protection
- Safe JSON storage: missing/empty files handled, corrupt files backed up, atomic writes
- Premium dark cinema theme, sidebar navigation, success/error messages

## Folder structure
```
Cinema_Ticket_Booking/
├── app.py                      # Streamlit entry point, theme, sidebar, Home page
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/config.toml      # dark theme colours
├── classes/
│   ├── __init__.py
│   └── movie.py                # Movie class (encapsulation + validation)
├── modules/
│   ├── __init__.py
│   └── movie_management.py     # MovieManager (logic) + Streamlit screens
├── data/
│   ├── movies.json             # []
│   ├── customers.json          # [] (used from Week 2)
│   └── bookings.json           # [] (used from Week 3)
└── utils/
    ├── __init__.py
    ├── file_handler.py         # ALL JSON reading/writing, ID generation
    └── helpers.py              # validation/format helpers, UI helpers
```
`seat.py`, `booking.py`, `customer.py`, `customer_management.py`, `ticket_booking.py` and
`dashboard.py` belong to later weeks and are added then.

## How to run
```bash
cd Cinema_Ticket_Booking
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```
The app opens at http://localhost:8501. Always start it from inside the project folder.

## Movie fields
`movie_id`, `name`, `genre`, `duration` (minutes, 1–600), `language`, `rating` (0–10),
`ticket_price` (> 0), `description` (max 500 characters).

## Testing instructions
**Automatic** (optional): copy `test_week1_week2.py` into the project root, then run
`python -m unittest test_week1_week2 -v`. It uses a temporary data folder.

**Manual checklist**
1. Run the app → Home page loads with 0 movies.
2. *Movie Management → Add Movie*: submit empty → error. Fill all fields → success, ID `MOV-001`.
3. Add the same name + language again → "already exists" error.
4. Enter rating 11 or price 0 → blocked by the form / validation.
5. *All Movies*: movie appears; search `dune`, `MOV-001`, a genre; use the genre filter.
6. *Update Movie*: change the price → saved; table shows the new price.
7. *Delete Movie*: tick the confirmation box, delete → movie removed.
8. Stop and restart the app → remaining movies are still there (data in `data/movies.json`).
9. Put `{bad` inside `data/movies.json` and reload → app still works; a `movies.json.corrupt_...` backup is created.

## For the Ticket Booking developer (Week 3)
```python
from modules.movie_management import MovieManager
m = MovieManager()
m.get_all_movies()            # list[Movie]
m.get_movie_by_id("MOV-001")  # Movie or None
m.movie_exists("MOV-001")     # bool
movie.ticket_price, movie.name, movie.to_dict()
```
- Read/write bookings with `utils.file_handler` (`BOOKINGS_FILE`, `add_record`, `generate_next_id("BKG", ...)`).
- Booking records must contain a **`movie_id`** key – movie deletion is blocked while any booking uses it.

## GitHub upload instructions
```bash
cd Cinema_Ticket_Booking
git init
git add .
git commit -m "Week 1 - Movie Management System"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
Suggested commit message: **`Week 1 - Movie Management System`**
