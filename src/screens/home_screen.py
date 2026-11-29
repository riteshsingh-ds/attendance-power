import streamlit as st

from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_screen():
    """Public product landing page. Visitors can explore before choosing a portal."""
    style_background_home()
    style_base_layout()
    header_home()

    st.markdown(
        """
        <section class="hero-wrap">
          <div class="eyebrow">SMART CLASSROOMS • AI-POWERED ATTENDANCE</div>
          <h1 class="hero-title">Attendance,<br><span>made intelligent.</span></h1>
          <p class="hero-copy">
            SnapClass helps teachers manage classroom attendance with AI-powered
            face and voice recognition, while giving students a simple place to
            view their enrolled subjects and attendance records.
          </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-kicker">EXPLORE SNAPCLASS</div>', unsafe_allow_html=True)
    st.markdown("## Everything your classroom needs")
    st.markdown(
        "Discover the platform first. You do not need an account to read about its features."
    )

    features = [
        ("01", "AI face attendance", "Recognise enrolled students from classroom photos and help teachers record attendance."),
        ("02", "Voice attendance", "Use the voice-attendance workflow available in the teacher dashboard."),
        ("03", "Subject management", "Create subjects, share joining codes and manage enrolled students."),
        ("04", "Attendance records", "Review attendance sessions and student-wise attendance information."),
        ("05", "Student dashboard", "Let students view enrolled subjects and their attendance history."),
        ("06", "Role-based portals", "Keep student and teacher workflows separate and easy to navigate."),
    ]
    cols = st.columns(3, gap="medium")
    for i, (number, title, description) in enumerate(features):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                  <div class="feature-number">{number}</div>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-kicker">HOW IT WORKS</div>', unsafe_allow_html=True)
    st.markdown("## A simple classroom workflow")
    steps = [
        ("1", "Choose your portal", "Teachers and students enter their respective portal."),
        ("2", "Sign in or create a profile", "Authenticate before accessing personal attendance information."),
        ("3", "Use the dashboard", "Teachers manage subjects and attendance; students view their records."),
    ]
    step_cols = st.columns(3, gap="medium")
    for i, (number, title, description) in enumerate(steps):
        with step_cols[i]:
            st.markdown(
                f"""
                <div class="step-card">
                  <div class="step-number">{number}</div>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-kicker">GET STARTED</div>', unsafe_allow_html=True)
    st.markdown("## Ready to enter SnapClass?")
    st.markdown(
        "Choose the portal that matches your role. The public information on this page is available without signing in."
    )

    student_col, teacher_col = st.columns(2, gap="large")
    with student_col:
        st.markdown(
            """
            <div class="portal-card">
              <div class="portal-icon">🎓</div>
              <h3>Student portal</h3>
              <p>Sign in with your face profile, or create your student profile when prompted.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Continue as Student", type="primary", use_container_width=True, key="public_student"):
            st.session_state["login_type"] = "student"
            st.rerun()

    with teacher_col:
        st.markdown(
            """
            <div class="portal-card">
              <div class="portal-icon">🧑‍🏫</div>
              <h3>Teacher portal</h3>
              <p>Sign in to your teacher account or register a new teacher profile.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Continue as Teacher", type="primary", use_container_width=True, key="public_teacher"):
            st.session_state["login_type"] = "teacher"
            st.rerun()

    st.markdown(
        """
        <div class="privacy-note">
          <strong>Your dashboard is private.</strong>
          Sign-in is required to access personal student and teacher data.
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer_home()
