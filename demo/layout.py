"""Parts shared by every page of the demo."""

from __future__ import annotations

import streamlit as st

import links


def footer() -> None:
    """Draw the link to the repository and the author line at the bottom of a page."""
    st.divider()
    st.markdown(f"The code and the papers are in the [repository on GitHub]({links.REPOSITORY_URL}).")
    st.caption("Developed by Reza Azad Gholami")
