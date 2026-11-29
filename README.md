# SnapClass — AI Attendance Platform

SnapClass is an AI-assisted classroom attendance application with separate student and teacher portals.

**Created and developed by Ritesh Kumar Singh.**

## Public landing page
Visitors can explore the product overview, features and workflow without signing in. Authentication is required only when entering a student or teacher portal.

## Features
- Student face-profile sign-in and profile creation flow
- Teacher registration and password login
- Subject creation and student enrollment using subject codes
- Face-based classroom attendance workflow
- Voice attendance workflow
- Attendance records and student dashboard

## Run locally
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Add the Supabase project credentials to `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "https://YOUR_PROJECT.supabase.co"
SUPABASE_KEY = "YOUR_SUPABASE_KEY"
```

4. Start the app: `streamlit run app.py`

The public landing page can render without Supabase credentials. Student and teacher data features require valid Supabase credentials and the database tables expected by the application.

## Important
Do not commit `.streamlit/secrets.toml` or expose your Supabase service-role key in source control. Configure secrets in your deployment platform.
