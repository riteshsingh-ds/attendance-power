import streamlit as st
from supabase import create_client, Client


def _create_supabase_client():
    """Return a client when credentials exist; keep public landing page usable otherwise."""
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception:
        return None


supabase: Client | None = _create_supabase_client()
