"""Streamlit theme overrides."""
CSS = """
<style>
:root{--ink:#1e293b;--muted:#64748b;--line:#e2e8f0;--primary:#6366f1}
.stApp{background:#f8fafc;color:var(--ink)}
[data-testid="stSidebar"]{background:#111827}
[data-testid="stSidebar"] *{color:#e5e7eb}
.block-container{padding-top:2rem;max-width:1440px}
[data-testid="stMetric"]{background:#fff;border:1px solid var(--line);padding:18px 20px;border-radius:14px;box-shadow:0 4px 16px #0f172a08}
[data-testid="stMetricValue"]{color:#1e293b;font-weight:700}
.stButton>button{border-radius:9px;border-color:#dbe1ea;font-weight:600}
[data-testid="stForm"]{background:white;border:1px solid var(--line);border-radius:14px;padding:1rem}
h1,h2,h3{letter-spacing:-.025em}
</style>
"""
