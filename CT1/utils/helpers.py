"""Reusable helper functions shared by every class and module.

Everything above the "Streamlit UI helpers" marker is plain Python (no Streamlit),
so the classes can use it without depending on the web interface.
"""

import html
import math

CURRENCY_SYMBOL = "Rs."


# ---------------------------------------------------------------- text and numbers
def clean_text(value):
    """Trim the text and collapse repeated spaces/newlines into single spaces."""
    if value is None:
        return ""
    return " ".join(str(value).split())


def clean_multiline_text(value):
    """Trim the text but keep its line breaks (used for descriptions)."""
    if value is None:
        return ""
    return str(value).strip()


def parse_int(value, field_name):
    """Convert ``value`` to a whole number or raise a friendly ValueError."""
    message = f"{field_name} must be a whole number."
    if isinstance(value, bool):
        raise ValueError(message)
    try:
        if isinstance(value, float):
            if not value.is_integer():
                raise ValueError(message)
            return int(value)
        return int(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(message) from None


def parse_float(value, field_name):
    """Convert ``value`` to a finite number or raise a friendly ValueError."""
    message = f"{field_name} must be a number."
    if isinstance(value, bool):
        raise ValueError(message)
    try:
        number = float(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(message) from None
    if not math.isfinite(number):
        raise ValueError(message)
    return number


def format_price(amount):
    """Format a ticket price, e.g. ``Rs. 1,200.00``."""
    return f"{CURRENCY_SYMBOL} {float(amount):,.2f}"


def format_duration(minutes):
    """Format minutes as hours and minutes, e.g. ``2h 15m``."""
    hours, mins = divmod(int(minutes), 60)
    if hours and mins:
        return f"{hours}h {mins}m"
    if hours:
        return f"{hours}h"
    return f"{mins}m"


# ===== Streamlit UI helpers =====
# Streamlit is imported inside each function so the rest of this file (and the
# classes that use it) can be imported and tested without Streamlit installed.
def set_flash(kind, message):
    """Queue a message that is shown after the next ``st.rerun()``."""
    import streamlit as st

    st.session_state.setdefault("_flash", []).append((kind, message))


def show_flash():
    """Display and clear all queued messages (call once near the top of a page)."""
    import streamlit as st

    for kind, message in st.session_state.pop("_flash", []):
        {"success": st.success, "error": st.error, "warning": st.warning}.get(kind, st.info)(message)


def show_table(rows, empty_message="No records to display."):
    """Show a list of dictionaries as a full-width data table."""
    import streamlit as st

    if not rows:
        st.info(empty_message)
        return
    try:
        st.dataframe(rows, hide_index=True, width="stretch")
    except Exception:  # older Streamlit versions use a different argument
        st.dataframe(rows, hide_index=True, use_container_width=True)


def render_stat_cards(cards):
    """Draw dashboard cards. ``cards`` is a list of (label, value, hint) tuples."""
    import streamlit as st

    for column, (label, value, hint) in zip(st.columns(len(cards)), cards):
        column.markdown(
            '<div class="stat-card">'
            f'<div class="stat-label">{html.escape(str(label))}</div>'
            f'<div class="stat-value">{html.escape(str(value))}</div>'
            f'<div class="stat-hint">{html.escape(str(hint))}</div>'
            "</div>",
            unsafe_allow_html=True,
        )
