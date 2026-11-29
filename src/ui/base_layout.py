import streamlit as st


def style_background_home():
    st.markdown(
        """
        <style>
        .stApp {
            background:
              radial-gradient(circle at 12% 8%, rgba(45, 212, 191, .14), transparent 28%),
              radial-gradient(circle at 90% 16%, rgba(99, 102, 241, .18), transparent 30%),
              #080d1b !important;
            color: #edf2ff;
        }
        [data-testid="stAppViewContainer"] > .main { background: transparent; }
        [data-testid="stMainBlockContainer"] {
            max-width: 1160px;
            padding-top: 1.1rem;
            padding-bottom: 2rem;
        }
        .site-nav {
            display:flex; align-items:center; gap:12px;
            padding: 8px 0 28px; border-bottom:1px solid rgba(255,255,255,.10);
            margin-bottom: 36px;
        }
        .brand-mark {
            width:42px; height:42px; border-radius:13px; display:flex;
            align-items:center; justify-content:center; color:#07111d;
            font-weight:900; font-size:22px;
            background:linear-gradient(135deg,#5eead4,#60a5fa);
            box-shadow:0 8px 30px rgba(45,212,191,.2);
        }
        .brand-mark.small { width:34px; height:34px; font-size:18px; }
        .brand-name { color:#f8fafc; font-size:22px; font-weight:800; letter-spacing:-.7px; }
        .nav-caption { margin-left:auto; color:#8290aa; font-size:11px; letter-spacing:2px; }
        .hero-wrap {
            padding: 44px 0 54px; max-width: 850px;
        }
        .eyebrow,.section-kicker {
            color:#5eead4; font-size:11px; font-weight:800; letter-spacing:2.4px;
            margin-bottom:14px;
        }
        .hero-title {
            color:#f8fafc; font-size:clamp(46px,7vw,76px); line-height:1.02;
            letter-spacing:-3px; font-weight:850; margin:0 0 22px;
        }
        .hero-title span {
            background:linear-gradient(90deg,#5eead4,#93c5fd);
            -webkit-background-clip:text; background-clip:text; color:transparent;
        }
        .hero-copy { color:#aab6ca; font-size:18px; line-height:1.8; max-width:700px; }
        .section-kicker { margin-top:44px; margin-bottom:10px; }
        h1,h2,h3 { color:#f8fafc !important; }
        h2 { letter-spacing:-1px; }
        p, .stMarkdown { color:#aab6ca; }
        .feature-card,.step-card,.portal-card {
            background:linear-gradient(145deg,rgba(20,31,54,.94),rgba(13,22,40,.94));
            border:1px solid rgba(148,163,184,.16); border-radius:18px;
            padding:22px; min-height:190px; margin:8px 0;
            box-shadow:0 12px 35px rgba(0,0,0,.12);
        }
        .feature-number,.step-number {
            color:#5eead4; font-weight:900; font-size:13px; letter-spacing:1px;
            margin-bottom:18px;
        }
        .feature-card h3,.step-card h3,.portal-card h3 {
            font-size:19px; margin:0 0 10px; letter-spacing:-.3px;
        }
        .feature-card p,.step-card p,.portal-card p {
            color:#9eacc2; font-size:14px; line-height:1.65; margin:0;
        }
        .portal-card { min-height:170px; }
        .portal-icon { font-size:27px; margin-bottom:12px; }
        .privacy-note {
            margin:32px 0 10px; padding:16px 18px; border-radius:12px;
            border:1px solid rgba(94,234,212,.22); background:rgba(20,184,166,.07);
            color:#aab6ca; font-size:14px;
        }
        .privacy-note strong { color:#5eead4; }
        .creator-footer {
            margin-top:56px; padding:24px 8px 8px; border-top:1px solid rgba(255,255,255,.1);
            display:flex; flex-direction:column; align-items:center; gap:5px;
            color:#8290aa; font-size:13px; text-align:center;
        }
        .creator-footer strong { color:#e2e8f0; font-size:15px; }
        .footer-product { color:#64748b; font-size:10px; letter-spacing:2px; margin-top:7px; }
        div.stButton > button {
            border-radius:12px !important; border:1px solid rgba(94,234,212,.3) !important;
            background:linear-gradient(90deg,#0f766e,#2563eb) !important;
            color:white !important; min-height:48px; font-weight:700;
        }
        div.stButton > button:hover { border-color:#5eead4 !important; transform:translateY(-1px); }
        [data-testid="stSidebar"] { background:#0b1324; }
        @media (max-width:650px) {
            .nav-caption { display:none; }
            .hero-wrap { padding-top:20px; }
            .hero-copy { font-size:16px; }
            .hero-title { letter-spacing:-2px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
        .stApp { background:#0b1220 !important; color:#edf2ff; }
        [data-testid="stMainBlockContainer"] { max-width:1160px; padding-top:1.2rem; }
        h1,h2,h3,h4,p,label { color:#edf2ff; }
        div.stButton > button {
            border-radius:12px !important; background:#2563eb !important;
            color:white !important; border:1px solid #3b82f6 !important;
        }
        div.stButton > button[kind="secondary"] { background:#334155 !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    st.markdown(
        """
        <style>
        #MainMenu, footer { visibility:hidden; }
        header[data-testid="stHeader"] { background:transparent; }
        h1,h2,h3,h4,p { font-family: 'Outfit', sans-serif; }
        .block-container { padding-top:1.2rem !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
