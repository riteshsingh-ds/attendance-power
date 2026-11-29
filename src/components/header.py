import streamlit as st


def header_home():
    st.markdown(
        """
        <div class="site-nav">
          <div class="brand-mark">S</div>
          <div class="brand-name">SnapClass</div>
          <div class="nav-caption">AI ATTENDANCE PLATFORM</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def header_dashboard():
    st.markdown(
        """
        <div class="dashboard-brand">
          <div class="brand-mark small">S</div>
          <div class="brand-name">SnapClass</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
