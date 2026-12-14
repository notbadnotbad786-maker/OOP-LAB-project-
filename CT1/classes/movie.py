"""Movie class - one movie in the cinema catalogue.

Encapsulation: every attribute is private (``_name`` ...) and can only be changed
through a property setter that validates the new value. An invalid value raises
``ValueError`` with a message that can be shown directly to the user.
"""

import re

from utils.helpers import (
    clean_multiline_text,
    clean_text,
    format_price,
    parse_float,
    parse_int,
)


class Movie:
    ID_PREFIX = "MOV"
    ID_PATTERN = re.compile(r"^MOV-\d{3,}$")
    FIELDS = (
        "movie_id",
        "name",
        "genre",
        "duration",
        "language",
        "rating",
        "ticket_price",
        "description",
    )

    MAX_NAME_LENGTH = 100
    MIN_TEXT_LENGTH = 2
    MAX_GENRE_LENGTH = 40
    MAX_LANGUAGE_LENGTH = 30
    MAX_DESCRIPTION_LENGTH = 500
    MIN_DURATION = 1
    MAX_DURATION = 600  # minutes
    MIN_RATING = 0.0
    MAX_RATING = 10.0
    MAX_TICKET_PRICE = 100000.0

    def __init__(self, movie_id, name, genre, duration, language, rating, ticket_price, description):
        self._movie_id = self._validate_id(movie_id)
        self.name = name
        self.genre = genre
        self.duration = duration
        self.language = language
        self.rating = rating
        self.ticket_price = ticket_price
        self.description = description

    # ------------------------------------------------------------- validation
    @classmethod
    def _validate_id(cls, movie_id):
        value = clean_text(movie_id).upper()
        if not cls.ID_PATTERN.match(value):
            raise ValueError("Movie ID must look like MOV-001.")
        return value

    # ------------------------------------------------------------- properties
    @property
    def movie_id(self):
        """Read-only: the ID never changes after the movie is created."""
        return self._movie_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = clean_text(value)
        if not value:
            raise ValueError("Movie name is required.")
        if len(value) > self.MAX_NAME_LENGTH:
            raise ValueError(f"Movie name must be at most {self.MAX_NAME_LENGTH} characters.")
        self._name = value

    @property
    def genre(self):
        return self._genre

    @genre.setter
    def genre(self, value):
        value = clean_text(value)
        if not value:
            raise ValueError("Genre is required.")
        if len(value) < self.MIN_TEXT_LENGTH or len(value) > self.MAX_GENRE_LENGTH:
            raise ValueError(
                f"Genre must be {self.MIN_TEXT_LENGTH}-{self.MAX_GENRE_LENGTH} characters long."
            )
        if not any(ch.isalpha() for ch in value):
            raise ValueError("Genre must contain letters.")
        self._genre = value

    @property
    def duration(self):
        """Duration in minutes."""
        return self._duration

    @duration.setter
    def duration(self, value):
        minutes = parse_int(value, "Duration")
        if minutes < self.MIN_DURATION or minutes > self.MAX_DURATION:
            raise ValueError(
                f"Duration must be between {self.MIN_DURATION} and {self.MAX_DURATION} minutes."
            )
        self._duration = minutes

    @property
    def language(self):
        return self._language

    @language.setter
    def language(self, value):
        value = clean_text(value)
        if not value:
            raise ValueError("Language is required.")
        if len(value) < self.MIN_TEXT_LENGTH or len(value) > self.MAX_LANGUAGE_LENGTH:
            raise ValueError(
                f"Language must be {self.MIN_TEXT_LENGTH}-{self.MAX_LANGUAGE_LENGTH} characters long."
            )
        if not all(ch.isalpha() or ch in " -" for ch in value):
            raise ValueError("Language may only contain letters, spaces and hyphens.")
        self._language = value

    @property
    def rating(self):
        """Rating on a 0-10 scale (one decimal place)."""
        return self._rating

    @rating.setter
    def rating(self, value):
        number = parse_float(value, "Rating")
        if number < self.MIN_RATING or number > self.MAX_RATING:
            raise ValueError(f"Rating must be between {self.MIN_RATING:.0f} and {self.MAX_RATING:.0f}.")
        self._rating = round(number, 1)

    @property
    def ticket_price(self):
        return self._ticket_price

    @ticket_price.setter
    def ticket_price(self, value):
        number = parse_float(value, "Ticket price")
        if number <= 0:
            raise ValueError("Ticket price must be greater than zero.")
        if number > self.MAX_TICKET_PRICE:
            raise ValueError(f"Ticket price must not exceed {self.MAX_TICKET_PRICE:,.0f}.")
        self._ticket_price = round(number, 2)

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        value = clean_multiline_text(value)
        if not value:
            raise ValueError("Description is required.")
        if len(value) > self.MAX_DESCRIPTION_LENGTH:
            raise ValueError(
                f"Description must be at most {self.MAX_DESCRIPTION_LENGTH} characters."
            )
        self._description = value

    # ---------------------------------------------------------- serialisation
    def to_dict(self):
        """Return a JSON-serialisable dictionary."""
        return {
            "movie_id": self._movie_id,
            "name": self._name,
            "genre": self._genre,
            "duration": self._duration,
            "language": self._language,
            "rating": self._rating,
            "ticket_price": self._ticket_price,
            "description": self._description,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a validated Movie from a stored dictionary."""
        if not isinstance(data, dict):
            raise ValueError("Movie record must be a dictionary.")
        missing = [field for field in cls.FIELDS if field not in data]
        if missing:
            raise ValueError("Movie record is missing: " + ", ".join(missing))
        return cls(**{field: data[field] for field in cls.FIELDS})

    # ---------------------------------------------------------------- dunders
    def __eq__(self, other):
        return isinstance(other, Movie) and self._movie_id == other._movie_id

    def __hash__(self):
        return hash(self._movie_id)

    def __repr__(self):
        return f"Movie({self._movie_id!r}, {self._name!r})"

    def __str__(self):
        return (
            f"{self._movie_id} | {self._name} ({self._language}, {self._genre}) | "
            f"{self._duration} min | {self._rating}/10 | {format_price(self._ticket_price)}"
        )
