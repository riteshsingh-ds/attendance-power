import streamlit as st


CREATOR = "Ritesh Kumar Singh"


def footer_home():
    st.markdown(
        f"""
        <div class="creator-footer">
          <span>Designed &amp; developed by</span>
          <strong>{CREATOR}</strong>
          <span class="footer-product">SNAPCLASS · AI ATTENDANCE PLATFORM</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer_dashboard():
    st.markdown(
        f"""
        <div class="creator-footer dashboard-footer">
          <span>Created &amp; developed by</span>
          <strong>{CREATOR}</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )
