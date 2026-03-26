import streamlit as st
import pandas as pd
import json
import uuid
from datetime import datetime, date, timedelta
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Left Angle Scheduler",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp { background: #f5f7fa; color: #1a2236; }

/* ── Main content text — dark on white, scoped away from sidebar ── */
.main p, .main span, .main div, .main label,
.main li, .main td, .main th, .main code {
    color: #1a2236;
}

/* ── Sidebar — keep everything light on dark navy ── */
[data-testid="stSidebar"] {
    background: #1a2236 !important;
    border-right: 1px solid #2e3f5c;
}
/* Every element inside sidebar gets light text */
[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] a,
[data-testid="stSidebar"] button {
    color: #c8d4e8 !important;
}
[data-testid="stSidebar"] hr { border-color: #2e3f5c !important; }
[data-testid="stSidebar"] .stRadio label {
    font-size: 0.85rem !important;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #c8d4e8 !important;
}

/* ── Headers (main area only) ── */
.main h1, .main h2, .main h3, .main h4, .main h5, .main h6 {
    font-family: 'Space Mono', monospace !important;
    color: #0d1a2e !important;
}

/* ── Streamlit markdown ── */
.stMarkdown p, .stMarkdown span, .stMarkdown li,
.stMarkdown strong, .stMarkdown em, .stMarkdown code {
    color: #1a2236 !important;
}

/* ── Input placeholder text ── */
::placeholder { color: #7a93b8 !important; opacity: 1 !important; }
::-webkit-input-placeholder { color: #7a93b8 !important; }
::-moz-placeholder { color: #7a93b8 !important; }

/* ── Input fields ── */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
.stDateInput input {
    background: #ffffff !important;
    border: 1px solid #b0c4de !important;
    color: #1a2236 !important;
    border-radius: 6px;
}
.stTextInput input:focus, .stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: #0055cc !important;
    box-shadow: 0 0 0 2px rgba(0,85,204,0.15) !important;
}

/* ── Form labels ── */
.stTextInput label, .stNumberInput label, .stTextArea label,
.stDateInput label, .stSelectbox label, .stMultiSelect label,
.stCheckbox label, .stRadio label, .stSlider label {
    color: #1a2236 !important;
    font-weight: 500;
}

/* ── Selectbox ── */
[data-baseweb="select"] div,
[data-baseweb="select"] span,
[data-baseweb="select"] input {
    color: #1a2236 !important;
    background-color: #ffffff !important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] div {
    color: #1a2236 !important;
}

/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #dde4f0;
    border-radius: 8px;
    padding: 16px 20px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
[data-testid="stMetricLabel"] {
    color: #3a5a8a !important;
    font-size: 0.75rem !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
[data-testid="stMetricValue"] {
    color: #0033aa !important;
    font-family: 'Space Mono', monospace !important;
}
[data-testid="stMetricDelta"] { color: #1a6e3a !important; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #0055cc, #0033aa);
    color: white !important;
    border: none;
    border-radius: 6px;
    font-family: 'Space Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    padding: 8px 18px;
    transition: all 0.2s;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #0077ee, #0055cc);
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0,80,200,0.25);
}

/* ── Right Angle push button ── */
.ra-btn > button {
    background: linear-gradient(135deg, #006633, #004422) !important;
    font-size: 0.8rem !important;
    padding: 10px 22px !important;
}
.ra-btn > button:hover {
    background: linear-gradient(135deg, #008844, #006633) !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: #eef1f7;
    border-bottom: 2px solid #dde4f0;
    gap: 4px;
    border-radius: 8px 8px 0 0;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #3a5a8a !important;
    font-family: 'Space Mono', monospace;
    font-size: 0.73rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    border-radius: 6px 6px 0 0;
}
.stTabs [aria-selected="true"] {
    background: #ffffff !important;
    color: #0033aa !important;
    border-bottom: 2px solid #0033aa !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border: 1px solid #dde4f0;
    border-radius: 8px;
    background: white;
}
[data-testid="stDataFrame"] * { color: #1a2236 !important; }



/* ── Expander ── */
.streamlit-expanderHeader {
    background: #eef1f7 !important;
    border: 1px solid #dde4f0 !important;
    border-radius: 6px !important;
    color: #1a2236 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.75rem !important;
}
.streamlit-expanderHeader p { color: #1a2236 !important; }
[data-testid="stExpander"] summary { color: #1a2236 !important; }
[data-testid="stExpander"] summary * { color: #1a2236 !important; }

/* ── Forms ── */
[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #dde4f0;
    border-radius: 8px;
    padding: 16px;
}

/* ── Info / warning / success / error boxes (native) ── */
[data-testid="stAlert"] { color: #1a2236 !important; }
[data-testid="stAlert"] p { color: #1a2236 !important; }
.stAlert p { color: #1a2236 !important; }

/* ── Progress bar ── */
.stProgress > div > div {
    background: linear-gradient(90deg, #0044cc, #0099ff);
    border-radius: 4px;
}

/* ── Status badges ── */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.7rem;
    font-family: 'Space Mono', monospace;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    font-weight: 700;
}
.badge-planned    { background: #e8f0ff; color: #0033aa; border: 1px solid #aac0ee; }
.badge-loading    { background: #e6f9ee; color: #005522; border: 1px solid #88ccaa; }
.badge-in-transit { background: #fff8e6; color: #7a5500; border: 1px solid #ddbb66; }
.badge-offloading { background: #fff0f3; color: #990033; border: 1px solid #ee99aa; }
.badge-complete   { background: #eef0f5; color: #334466; border: 1px solid #aabbcc; }

/* ── Vessel cards ── */
.vessel-card {
    background: #ffffff;
    border: 1px solid #dde4f0;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 12px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
    transition: border-color 0.2s, box-shadow 0.2s;
    color: #1a2236;
}
.vessel-card:hover { border-color: #0055cc; box-shadow: 0 4px 16px rgba(0,85,204,0.1); }
.vessel-card * { color: #1a2236; }

/* ── Diversion card ── */
.diversion-card {
    background: #fffbf0;
    border: 1px solid #e8cc80;
    border-left: 4px solid #cc9900;
    border-radius: 6px;
    padding: 10px 14px;
    margin: 6px 0;
    font-size: 0.85rem;
    color: #3a2a00;
}
.diversion-card * { color: #3a2a00; }

/* ── RA push card ── */
.ra-push-card {
    background: #f0fff6;
    border: 1px solid #88ddaa;
    border-left: 4px solid #00aa55;
    border-radius: 8px;
    padding: 16px 20px;
    margin: 12px 0;
    color: #003322;
}
.ra-push-card * { color: #003322; }
.ra-push-card.sent { background: #e8f5ee; border-color: #00aa55; opacity: 0.9; }

/* ── Section headers ── */
.section-header {
    font-family: 'Space Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #3a5a8a;
    border-bottom: 1px solid #dde4f0;
    padding-bottom: 8px;
    margin-bottom: 16px;
}

/* ── Alert custom boxes ── */
.alert-warning {
    background: #fffbea;
    border-left: 3px solid #cc9900;
    padding: 10px 16px;
    border-radius: 0 6px 6px 0;
    margin: 8px 0;
    color: #5a3a00;
}
.alert-info {
    background: #eef5ff;
    border-left: 3px solid #0055cc;
    padding: 10px 16px;
    border-radius: 0 6px 6px 0;
    margin: 8px 0;
    color: #002266;
}
.alert-success {
    background: #eefff5;
    border-left: 3px solid #00aa55;
    padding: 10px 16px;
    border-radius: 0 6px 6px 0;
    margin: 8px 0;
    color: #003322;
}
.alert-error {
    background: #fff0f3;
    border-left: 3px solid #cc2244;
    padding: 10px 16px;
    border-radius: 0 6px 6px 0;
    margin: 8px 0;
    color: #660011;
}

/* ── Logo ── */
.logo-text {
    font-family: 'Space Mono', monospace;
    font-size: 1.3rem;
    font-weight: 700;
    color: #00aaff;
    letter-spacing: -0.02em;
}
.logo-sub {
    font-size: 0.62rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #8899bb;
}

/* ── Checkbox text ── */
.stCheckbox span { color: #1a2236 !important; }

/* ── Download button ── */
.stDownloadButton > button {
    background: #eef1f7 !important;
    color: #1a2236 !important;
    border: 1px solid #b0c4de !important;
    border-radius: 6px;
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
}
.stDownloadButton > button:hover {
    background: #dde6f5 !important;
    border-color: #0055cc !important;
}

/* ── Column container text ── */
[data-testid="column"] { color: #1a2236; }

/* ── Balloons etc keep white fine ── */
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# DATA LAYER
# ══════════════════════════════════════════════════════════════════════════════
DATA_FILE = Path("vessel_data.json")

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"voyages": {}, "customers": {}, "products": {}, "audit_log": [], "ra_pushes": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2, default=str)

def init_session():
    if "data" not in st.session_state:
        st.session_state.data = load_data()
        if "ra_pushes" not in st.session_state.data:
            st.session_state.data["ra_pushes"] = []
        if not st.session_state.data["customers"]:
            seed_demo_data()

def seed_demo_data():
    d = st.session_state.data
    d["customers"] = {
        "C001": {"name": "J650 Valero Terminal", "contact": "ops@valero.com", "location": "Houston, TX"},
        "C002": {"name": "J990 Exxon",           "contact": "trade@exxon.com", "location": "Baytown, TX"},
    }
    d["products"] = {
        "P001": {"name": "Regular Summer CBOB", "unit": "BBL", "category": "Fuel"},
        "P002": {"name": "Regular Winter CBOB", "unit": "BBL", "category": "Fuel"},
        "P004": {"name": "Diesel (ULSD)",       "unit": "BBL", "category": "Distillate"},
    }
    save_data(d)

def log_audit(action, details):
    d = st.session_state.data
    d.setdefault("audit_log", []).append({
        "ts": datetime.now().isoformat(), "action": action,
        "details": details, "user": "planner"
    })
    save_data(d)

def get_voyage(vid):
    return st.session_state.data["voyages"].get(vid, {})

def save_voyage(vid, voyage):
    st.session_state.data["voyages"][vid] = voyage
    save_data(st.session_state.data)


# ══════════════════════════════════════════════════════════════════════════════
# BUSINESS LOGIC
# ══════════════════════════════════════════════════════════════════════════════
VOYAGE_STATUSES = ["Planned", "Loading", "In Transit", "Offloading", "Complete"]
STATUS_BADGE_CLASS = {
    "Planned": "badge-planned", "Loading": "badge-loading",
    "In Transit": "badge-in-transit", "Offloading": "badge-offloading", "Complete": "badge-complete",
}

def status_badge(status):
    cls = STATUS_BADGE_CLASS.get(status, "badge-planned")
    return f'<span class="badge {cls}">{status}</span>'

def compute_voyage_summary(voyage):
    total_qty = total_value = offloaded_qty = diverted_qty = 0.0
    for lot in voyage.get("lots", []):
        total_qty     += lot.get("qty_planned", 0)
        total_value   += lot.get("qty_planned", 0) * lot.get("price_per_unit", 0)
        offloaded_qty += lot.get("qty_offloaded", 0)
        diverted_qty  += lot.get("qty_diverted", 0)
    return {"total_qty": total_qty, "total_value": total_value,
            "offloaded_qty": offloaded_qty, "diverted_qty": diverted_qty,
            "remaining_qty": total_qty - offloaded_qty - diverted_qty}

def days_until(date_str):
    if not date_str:
        return 9999
    try:
        return (datetime.strptime(date_str, "%Y-%m-%d").date() - date.today()).days
    except:
        return 9999

def build_ra_payload(vid, voyage, d):
    lots_out = []
    for lot in voyage.get("lots", []):
        cust = d["customers"].get(lot.get("customer_id", ""), {})
        prod = d["products"].get(lot.get("product_id", ""), {})
        divs = []
        for dv in lot.get("diversions", []):
            tc = d["customers"].get(dv.get("to_customer_id", ""), {})
            divs.append({
                "diversion_id":    dv.get("diversion_id"),
                "to_customer":     tc.get("name", ""),
                "to_customer_id":  dv.get("to_customer_id"),
                "qty_bbl":         dv.get("qty", 0),
                "deal_ref":        dv.get("new_deal_ref", ""),
                "date":            dv.get("date", ""),
                "reason":          dv.get("reason", ""),
                "price_per_unit":  dv.get("new_price", 0),
            })
        lots_out.append({
            "lot_no":          lot.get("lot_no"),
            "deal_ref":        lot.get("deal_ref"),
            "customer_name":   cust.get("name", ""),
            "customer_id":     lot.get("customer_id"),
            "product_name":    prod.get("name", ""),
            "product_id":      lot.get("product_id"),
            "unit":            prod.get("unit", "BBL"),
            "incoterm":        lot.get("incoterm", ""),
            "qty_planned":     lot.get("qty_planned", 0),
            "qty_confirmed":   lot.get("qty_confirmed", 0),
            "qty_offloaded":   lot.get("qty_offloaded", 0),
            "qty_diverted":    lot.get("qty_diverted", 0),
            "price_per_unit":  lot.get("price_per_unit", 0),
            "lot_status":      lot.get("status", ""),
            "diversions":      divs,
        })
    return {
        "export_ts":      datetime.now().isoformat(),
        "voyage_id":      vid,
        "voyage_ref":     voyage.get("voyage_ref"),
        "vessel_name":    voyage.get("vessel_name"),
        "vessel_type":    voyage.get("vessel_type", ""),
        "origin_port":    voyage.get("origin_port"),
        "dest_port":      voyage.get("dest_port"),
        "terminal":       voyage.get("terminal", ""),
        "eta_load":       voyage.get("eta_load"),
        "eta_depart":     voyage.get("eta_depart"),
        "eta_offload":    voyage.get("eta_offload"),
        "completed_at":   voyage.get("completed_at", ""),
        "voyage_status":  voyage.get("status"),
        "vessel_capacity":voyage.get("vessel_capacity", 0),
        "notes":          voyage.get("notes", ""),
        "lots":           lots_out,
    }


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="padding: 20px 0 30px 0; text-align:center;">
            <div style="font-family:'Space Mono',monospace; font-size:1.3rem; font-weight:700; color:#00aaff !important; letter-spacing:-0.02em;">⛴ Left Angle</div>
            <div style="font-size:0.62rem; letter-spacing:0.15em; text-transform:uppercase; color:#8899bb !important;">Marine Batch Scheduler</div>
        </div>
        """, unsafe_allow_html=True)
        nav = st.radio("Navigation",
            ["📊 Dashboard", "🚢 Voyages", "➕ New Voyage", "📦 Lot Management",
             "🔀 Product Diversion", "📈 Analytics", "⚙️ Reference Data"],
            label_visibility="collapsed")
        st.markdown("---")
        d = st.session_state.data
        voyages = d["voyages"]
        active = [v for v in voyages.values() if v.get("status") != "Complete"]
        st.markdown(f"""
        <div style="padding:10px; font-size:0.75rem; color:#c8d4e8 !important;">
            <div style="margin-bottom:6px; color:#8899bb; letter-spacing:0.08em; text-transform:uppercase;">Fleet Status</div>
            <div style="color:#c8d4e8 !important;">Active: <span style="color:#00aaff !important; font-weight:600;">{len(active)}</span></div>
            <div style="color:#c8d4e8 !important;">Total Voyages: <span style="color:#c8d4e8 !important;">{len(voyages)}</span></div>
            <div style="color:#c8d4e8 !important;">Customers: <span style="color:#c8d4e8 !important;">{len(d['customers'])}</span></div>
        </div>
        """, unsafe_allow_html=True)
    return nav


# ══════════════════════════════════════════════════════════════════════════════
# DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
def page_dashboard():
    st.markdown("## Dashboard")
    d = st.session_state.data
    voyages = d["voyages"]
    if not voyages:
        st.markdown('<div class="alert-info">No voyages yet. Use <b>New Voyage</b> to get started.</div>', unsafe_allow_html=True)
        return

    total_v   = len(voyages)
    active_v  = sum(1 for v in voyages.values() if v["status"] != "Complete")
    in_trans  = sum(1 for v in voyages.values() if v["status"] == "In Transit")
    offload   = sum(1 for v in voyages.values() if v["status"] == "Offloading")
    total_val = sum(compute_voyage_summary(v)["total_value"] for v in voyages.values())

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Voyages", total_v)
    c2.metric("Active", active_v)
    c3.metric("In Transit", in_trans)
    c4.metric("Offloading", offload)
    c5.metric("Total Value ($)", f"${total_val:,.0f}")
    st.markdown("<br>", unsafe_allow_html=True)

    alerts = []
    for vid, v in voyages.items():
        days = days_until(v.get("eta_offload", ""))
        if v["status"] != "Complete" and 0 <= days <= 3:
            alerts.append(f"⚠️ <b>{v['vessel_name']}</b> ({v['voyage_ref']}) — Offload in <b>{days}d</b>")
        if v["status"] != "Complete" and days < 0:
            alerts.append(f"🔴 <b>{v['vessel_name']}</b> ({v['voyage_ref']}) — Overdue by <b>{abs(days)}d</b>")
    if alerts:
        st.markdown('<div class="section-header">Active Alerts</div>', unsafe_allow_html=True)
        for a in alerts:
            st.markdown(f'<div class="alert-warning">{a}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-header">Voyage Overview</div>', unsafe_allow_html=True)
    rows = []
    for vid, v in voyages.items():
        s = compute_voyage_summary(v)
        rows.append({
            "Ref": v.get("voyage_ref", vid[:8]),
            "Vessel": v.get("vessel_name", "—"),
            "Origin": v.get("origin_port", "—"),
            "Destination": v.get("dest_port", "—"),
            "ETA Offload": v.get("eta_offload", "—"),
            "Status": v.get("status", "—"),
            "Lots": len(v.get("lots", [])),
            "Planned BBL": f"{s['total_qty']:,.0f}",
            "Value ($)": f"${s['total_value']:,.0f}",
            "Offloaded": f"{s['offloaded_qty']:,.0f}",
        })
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-header">Status Distribution</div>', unsafe_allow_html=True)
        sc = {}
        for v in voyages.values():
            sc[v.get("status","Unknown")] = sc.get(v.get("status","Unknown"), 0) + 1
        colors = {"Planned":"#5599ff","Loading":"#22bb66","In Transit":"#f0aa00","Offloading":"#ee4466","Complete":"#88aacc"}
        fig = go.Figure(go.Pie(labels=list(sc.keys()), values=list(sc.values()),
            marker_colors=[colors.get(k,"#888") for k in sc], hole=0.55,
            textfont=dict(family="Space Mono", size=11)))
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#1a2236", showlegend=True, margin=dict(l=10,r=10,t=10,b=10), height=260,
            legend=dict(font=dict(family="Space Mono", size=10, color="#1a2236")))
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.markdown('<div class="section-header">Upcoming Offloads (30 Days)</div>', unsafe_allow_html=True)
        upcoming = []
        for v in voyages.values():
            d_off = v.get("eta_offload")
            if d_off and v["status"] != "Complete":
                days = days_until(d_off)
                if days <= 30:
                    upcoming.append({"Vessel": v["vessel_name"], "Days": days})
        if upcoming:
            uf = pd.DataFrame(sorted(upcoming, key=lambda x: x["Days"]))
            fig2 = go.Figure(go.Bar(x=uf["Vessel"], y=uf["Days"],
                marker_color=["#ee2244" if d < 0 else "#f0aa00" if d <= 3 else "#0055cc" for d in uf["Days"]],
                text=[f"{d}d" for d in uf["Days"]], textposition="outside",
                textfont=dict(family="Space Mono", size=10, color="#1a2236")))
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#1a2236", yaxis=dict(title="Days", gridcolor="#dde4f0", color="#1a2236"),
                xaxis=dict(gridcolor="#dde4f0", color="#1a2236"),
                margin=dict(l=10,r=10,t=10,b=10), height=260)
            st.plotly_chart(fig2, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# VOYAGE LIST
# ══════════════════════════════════════════════════════════════════════════════
def page_voyages():
    st.markdown("## Voyage Registry")
    d = st.session_state.data
    voyages = d["voyages"]
    if not voyages:
        st.markdown('<div class="alert-info">No voyages. Create one with <b>New Voyage</b>.</div>', unsafe_allow_html=True)
        return

    col_f1, col_f2 = st.columns([2, 2])
    filter_status = col_f1.selectbox("Filter Status", ["All"] + VOYAGE_STATUSES)
    filter_vessel = col_f2.text_input("Search Vessel / Ref", "")

    for vid, v in sorted(voyages.items(), key=lambda x: x[1].get("eta_offload", "9999")):
        if filter_status != "All" and v["status"] != filter_status:
            continue
        sl = filter_vessel.lower()
        if sl and sl not in v.get("vessel_name","").lower() and sl not in v.get("voyage_ref","").lower():
            continue

        s = compute_voyage_summary(v)
        days = days_until(v.get("eta_offload",""))
        days_label = f"{days}d" if days >= 0 else f"<span style='color:#cc2244; font-weight:700;'>{days}d OVERDUE</span>"

        with st.container():
            st.markdown(f"""
            <div class="vessel-card">
              <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                <div>
                  <span style="font-family:'Space Mono',monospace; font-size:1.05rem; color:#0d1a2e; font-weight:700;">
                    {v.get('vessel_name','Unnamed')}
                  </span>
                  <span style="color:#3a5a8a; font-size:0.8rem; margin-left:10px;">{v.get('voyage_ref','—')}</span>
                </div>
                <div>{status_badge(v.get('status','Planned'))}</div>
              </div>
              <div style="display:flex; gap:24px; margin-top:12px; font-size:0.83rem; color:#3a5a8a; flex-wrap:wrap;">
                <div>📍 <b style="color:#0d1a2e;">{v.get('origin_port','—')}</b> → <b style="color:#0d1a2e;">{v.get('dest_port','—')}</b></div>
                <div>⚓ ETA: <b style="color:#0d1a2e;">{v.get('eta_offload','—')}</b> ({days_label})</div>
                <div>📦 Lots: <b style="color:#0d1a2e;">{len(v.get('lots',[]))}</b></div>
                <div>⚖️ <b style="color:#0d1a2e;">{s['total_qty']:,.0f}</b> units planned</div>
                <div>💰 <b style="color:#0d1a2e;">${s['total_value']:,.0f}</b></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            col_a, col_b, col_c, col_d = st.columns([1, 1, 1, 4])
            with col_a:
                if st.button("📝 Edit", key=f"edit_{vid}"):
                    st.session_state["edit_voyage_id"] = vid
                    st.rerun()
            with col_b:
                if st.button("📋 Details", key=f"detail_{vid}"):
                    if st.session_state.get("detail_voyage_id") == vid:
                        del st.session_state["detail_voyage_id"]
                    else:
                        st.session_state["detail_voyage_id"] = vid
                    st.rerun()
            with col_c:
                if v["status"] != "Complete":
                    next_idx = VOYAGE_STATUSES.index(v["status"]) + 1
                    if next_idx < len(VOYAGE_STATUSES):
                        ns = VOYAGE_STATUSES[next_idx]
                        if st.button(f"→ {ns}", key=f"adv_{vid}"):
                            v["status"] = ns
                            if ns == "Complete":
                                v["completed_at"] = datetime.now().isoformat()
                            save_voyage(vid, v)
                            log_audit("STATUS_ADVANCE", f"{v['voyage_ref']} → {ns}")
                            st.success(f"Status → {ns}")
                            st.rerun()

            if st.session_state.get("detail_voyage_id") == vid:
                render_voyage_detail(vid, v)

    if "edit_voyage_id" in st.session_state:
        eid = st.session_state["edit_voyage_id"]
        if eid in voyages:
            st.markdown("---")
            st.markdown("### ✏️ Edit Voyage")
            render_edit_voyage(eid)
            if st.button("Close Editor"):
                del st.session_state["edit_voyage_id"]
                st.rerun()


# ── VOYAGE DETAIL ─────────────────────────────────────────────────────────────
def render_voyage_detail(vid, v):
    st.markdown("---")
    d = st.session_state.data
    lots = v.get("lots", [])

    s = compute_voyage_summary(v)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Planned",   f"{s['total_qty']:,.0f}")
    c2.metric("Offloaded", f"{s['offloaded_qty']:,.0f}")
    c3.metric("Diverted",  f"{s['diverted_qty']:,.0f}")
    c4.metric("Remaining", f"{s['remaining_qty']:,.0f}")
    st.markdown("<br>", unsafe_allow_html=True)

    if not lots:
        st.info("No lots assigned.")
    else:
        st.markdown('<div class="section-header">Lots & Batch Summary</div>', unsafe_allow_html=True)
        rows = []
        for lot in lots:
            cust = d["customers"].get(lot.get("customer_id",""), {})
            prod = d["products"].get(lot.get("product_id",""), {})
            rows.append({
                "Lot #":      lot.get("lot_no","—"),
                "Deal Ref":   lot.get("deal_ref","—"),
                "Customer":   cust.get("name","—"),
                "Product":    prod.get("name","—"),
                "Unit":       prod.get("unit","—"),
                "Planned":    f"{lot.get('qty_planned',0):,.2f}",
                "Confirmed":  f"{lot.get('qty_confirmed',0):,.2f}",
                "Offloaded":  f"{lot.get('qty_offloaded',0):,.2f}",
                "Diverted":   f"{lot.get('qty_diverted',0):,.2f}",
                "Price/Unit": f"${lot.get('price_per_unit',0):,.4f}",
                "Lot Status": lot.get("status","Planned"),
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        any_divs = any(lot.get("diversions") for lot in lots)
        if any_divs:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-header">Product Diversion Detail</div>', unsafe_allow_html=True)
            for lot in lots:
                if not lot.get("diversions"):
                    continue
                cust = d["customers"].get(lot.get("customer_id",""), {})
                prod = d["products"].get(lot.get("product_id",""), {})
                st.markdown(f"**{lot.get('lot_no')}** — {prod.get('name','?')} | Original customer: **{cust.get('name','?')}** | Deal: `{lot.get('deal_ref','?')}`")
                for dv in lot["diversions"]:
                    tc    = d["customers"].get(dv.get("to_customer_id",""), {})
                    qty   = dv.get("qty", 0)
                    unit  = prod.get("unit","BBL")
                    deal  = dv.get("new_deal_ref","") or "—"
                    dt    = dv.get("date","—")
                    rsn   = dv.get("reason","")
                    price = dv.get("new_price", lot.get("price_per_unit",0))
                    val   = qty * price
                    st.markdown(f"""
                    <div class="diversion-card">
                      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                        <div>
                          <span style="font-size:0.8rem; color:#7a5500;">🔀 Diverted to:</span>
                          <strong style="color:#1a2236; margin-left:6px;">{tc.get('name','?')}</strong>
                        </div>
                        <div style="font-family:'Space Mono',monospace; font-size:0.88rem; color:#003388;">
                          {qty:,.2f} {unit}
                        </div>
                      </div>
                      <div style="display:flex; gap:20px; margin-top:8px; font-size:0.78rem; color:#5a4400; flex-wrap:wrap;">
                        <div>📋 New Deal: <strong style="color:#1a2236;">{deal}</strong></div>
                        <div>📅 Date: <strong style="color:#1a2236;">{dt}</strong></div>
                        <div>💰 Price/Unit: <strong style="color:#1a2236;">${price:,.4f}</strong></div>
                        <div>💵 Value: <strong style="color:#1a2236;">${val:,.2f}</strong></div>
                      </div>
                      <div style="margin-top:6px; font-size:0.78rem; color:#6a5000;">
                        📝 Reason: {rsn}
                      </div>
                    </div>
                    """, unsafe_allow_html=True)
                st.markdown("")

            with st.expander("📊 Full Diversion Table (Exportable)"):
                drows = []
                for lot in lots:
                    if not lot.get("diversions"):
                        continue
                    prod = d["products"].get(lot.get("product_id",""), {})
                    orig_cust = d["customers"].get(lot.get("customer_id",""), {})
                    for dv in lot["diversions"]:
                        tc = d["customers"].get(dv.get("to_customer_id",""), {})
                        drows.append({
                            "Lot #":         lot.get("lot_no"),
                            "Original Deal": lot.get("deal_ref","—"),
                            "New Deal Ref":  dv.get("new_deal_ref","—"),
                            "From Customer": orig_cust.get("name","—"),
                            "To Customer":   tc.get("name","—"),
                            "Product":       prod.get("name","—"),
                            "Qty Diverted":  f"{dv.get('qty',0):,.2f}",
                            "Unit":          prod.get("unit","BBL"),
                            "Price/Unit":    f"${dv.get('new_price',0):,.4f}",
                            "Value":         f"${dv.get('qty',0)*dv.get('new_price',0):,.2f}",
                            "Date":          dv.get("date","—"),
                            "Reason":        dv.get("reason","—"),
                        })
                st.dataframe(pd.DataFrame(drows), use_container_width=True, hide_index=True)

    # ── Right Angle Push ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Right Angle Integration</div>', unsafe_allow_html=True)

    if v.get("status") != "Complete":
        st.markdown('<div class="alert-info">ℹ️ The <b>Push to Right Angle</b> button becomes available once the voyage is marked <b>Complete</b> and all details are finalized.</div>', unsafe_allow_html=True)
    else:
        ra_pushes = st.session_state.data.get("ra_pushes", [])
        prior_push = next((p for p in ra_pushes if p.get("voyage_id") == vid), None)

        if prior_push:
            st.markdown(f"""
            <div class="ra-push-card sent">
              <div style="display:flex; align-items:center; gap:10px; margin-bottom:6px;">
                <span style="font-size:1.2rem;">✅</span>
                <span style="font-family:'Space Mono',monospace; font-size:0.85rem; color:#004422; font-weight:700;">
                  PUSHED TO RIGHT ANGLE
                </span>
              </div>
              <div style="font-size:0.8rem; color:#1a4433;">
                Sent: <strong style="color:#003322;">{prior_push.get('pushed_at','?')}</strong> &nbsp;|&nbsp;
                Push ID: <code style="color:#003322; background:#d0f0e0; padding:1px 5px; border-radius:3px;">{prior_push.get('push_id','?')}</code> &nbsp;|&nbsp;
                Lots: <strong style="color:#003322;">{prior_push.get('lot_count',0)}</strong> &nbsp;|&nbsp;
                Total Vol: <strong style="color:#003322;">{prior_push.get('total_qty',0):,.0f} units</strong>
              </div>
            </div>
            """, unsafe_allow_html=True)

            col_re, col_dl = st.columns([1, 1])
            with col_re:
                if st.button("🔄 Re-Push to Right Angle", key=f"repush_{vid}"):
                    execute_ra_push(vid, v, d, is_repush=True)
            with col_dl:
                payload = build_ra_payload(vid, v, d)
                st.download_button(
                    "⬇️ Download RA Payload (JSON)",
                    data=json.dumps(payload, indent=2),
                    file_name=f"RA_{v.get('voyage_ref','voyage')}_{date.today()}.json",
                    mime="application/json",
                    key=f"dl_{vid}",
                )
        else:
            st.markdown(f"""
            <div class="ra-push-card">
              <div style="font-family:'Space Mono',monospace; font-size:0.88rem; color:#004422; font-weight:700; margin-bottom:8px;">
                ✅ Voyage Complete — Ready to Push
              </div>
              <div style="font-size:0.82rem; color:#1a4433;">
                This will finalize and export all lot, quantity, and diversion data to Right Angle.
                The voyage details will be locked once pushed.
              </div>
            </div>
            """, unsafe_allow_html=True)

            col_push, col_dl = st.columns([1, 1])
            with col_push:
                st.markdown('<div class="ra-btn">', unsafe_allow_html=True)
                if st.button("🚀 Push Finalized Details To Right Angle", key=f"ra_push_{vid}"):
                    execute_ra_push(vid, v, d, is_repush=False)
                st.markdown('</div>', unsafe_allow_html=True)
            with col_dl:
                payload = build_ra_payload(vid, v, d)
                st.download_button(
                    "⬇️ Download RA Payload (JSON)",
                    data=json.dumps(payload, indent=2),
                    file_name=f"RA_{v.get('voyage_ref','voyage')}_{date.today()}.json",
                    mime="application/json",
                    key=f"dl_{vid}",
                )

    if v.get("notes"):
        st.markdown(f"**Notes:** {v['notes']}")
    st.markdown("---")


def execute_ra_push(vid, voyage, d, is_repush=False):
    payload = build_ra_payload(vid, voyage, d)
    s = compute_voyage_summary(voyage)
    push_record = {
        "push_id":    str(uuid.uuid4())[:12].upper(),
        "voyage_id":  vid,
        "voyage_ref": voyage.get("voyage_ref"),
        "pushed_at":  datetime.now().isoformat(),
        "lot_count":  len(voyage.get("lots", [])),
        "total_qty":  s["total_qty"],
        "is_repush":  is_repush,
        "payload":    payload,
    }
    d.setdefault("ra_pushes", [])
    d["ra_pushes"] = [p for p in d["ra_pushes"] if p.get("voyage_id") != vid]
    d["ra_pushes"].append(push_record)
    save_data(d)
    log_audit("RA_PUSH", f"{voyage.get('voyage_ref')} — push_id: {push_record['push_id']}")
    label = "Re-push" if is_repush else "Push"
    st.success(f"✅ {label} to Right Angle complete! Push ID: `{push_record['push_id']}`")
    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# NEW VOYAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_new_voyage():
    st.markdown("## ➕ Create New Voyage")
    d = st.session_state.data

    with st.form("new_voyage_form"):
        st.markdown('<div class="section-header">Vessel & Routing</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        vessel_name  = c1.text_input("Vessel Name *", placeholder="MV Atlantic Star")
        voyage_ref   = c2.text_input("Voyage Reference *", placeholder="ATL-2025-001")
        vessel_type  = c3.selectbox("Vessel Type", ["Tanker","Chemical Carrier","LPG Carrier","VLCC","Product Tanker","Bulk Carrier"])

        c4, c5, c6 = st.columns(3)
        origin_port  = c4.text_input("Origin Port *", placeholder="Rotterdam")
        dest_port    = c5.text_input("Destination Port *", placeholder="Houston")
        terminal     = c6.text_input("Terminal / Berth", placeholder="T-3 Bayport")

        c7, c8, c9 = st.columns(3)
        eta_load     = c7.date_input("ETA Loading",   value=date.today() + timedelta(days=3))
        eta_depart   = c8.date_input("ETA Departure", value=date.today() + timedelta(days=7))
        eta_offload  = c9.date_input("ETA Offload *", value=date.today() + timedelta(days=21))

        c10, c11 = st.columns(2)
        vessel_cap = c10.number_input("Vessel Capacity (BBL)", min_value=0.0, value=200000.0, step=1000.0)
        notes      = c11.text_area("Notes / Comments", height=80)

        st.markdown('<div class="section-header">Initial Lot (Optional)</div>', unsafe_allow_html=True)
        add_lot  = st.checkbox("Add initial lot now")
        lot_data = {}
        if add_lot:
            lc1, lc2, lc3 = st.columns(3)
            lot_data["deal_ref"]    = lc1.text_input("Deal Reference", placeholder="DEAL-2025-001")
            cust_opts = {cid: cd["name"] for cid, cd in d["customers"].items()}
            lot_data["customer_id"] = lc2.selectbox("Customer", list(cust_opts.keys()), format_func=lambda x: cust_opts.get(x,x))
            prod_opts = {pid: pd_["name"] for pid, pd_ in d["products"].items()}
            lot_data["product_id"]  = lc3.selectbox("Product",  list(prod_opts.keys()), format_func=lambda x: prod_opts.get(x,x))
            lc4, lc5, lc6 = st.columns(3)
            lot_data["qty_planned"]    = lc4.number_input("Planned Qty (BBL)", min_value=0.0, value=0.0, step=1000.0)
            lot_data["price_per_unit"] = lc5.number_input("Price/BBL ($)",     min_value=0.0, value=0.0, step=0.0001, format="%.4f")
            lot_data["incoterm"]       = lc6.selectbox("Incoterm", ["FOB","CIF","CFR","DDP","EXW","DAP"])

        submitted = st.form_submit_button("🚢 Create Voyage", use_container_width=True)

    if submitted:
        if not vessel_name or not voyage_ref or not origin_port or not dest_port:
            st.error("Please fill in all required (*) fields.")
            return
        for v in d["voyages"].values():
            if v.get("voyage_ref") == voyage_ref:
                st.error(f"Voyage ref '{voyage_ref}' already exists.")
                return

        vid  = str(uuid.uuid4())
        lots = []
        if add_lot and lot_data.get("qty_planned", 0) > 0:
            lots.append({
                "lot_id": str(uuid.uuid4()), "lot_no": "LOT-001",
                "deal_ref": lot_data.get("deal_ref",""),
                "customer_id": lot_data.get("customer_id",""),
                "product_id":  lot_data.get("product_id",""),
                "qty_planned": lot_data.get("qty_planned",0),
                "qty_confirmed": 0, "qty_offloaded": 0, "qty_diverted": 0,
                "price_per_unit": lot_data.get("price_per_unit",0),
                "incoterm": lot_data.get("incoterm","FOB"),
                "status": "Planned", "diversions": [], "history": [],
            })
        voyage = {
            "vessel_name": vessel_name, "voyage_ref": voyage_ref, "vessel_type": vessel_type,
            "origin_port": origin_port, "dest_port": dest_port, "terminal": terminal,
            "eta_load": str(eta_load), "eta_depart": str(eta_depart), "eta_offload": str(eta_offload),
            "vessel_capacity": vessel_cap, "notes": notes, "status": "Planned", "lots": lots,
            "created_at": datetime.now().isoformat(), "updated_at": datetime.now().isoformat(),
        }
        save_voyage(vid, voyage)
        log_audit("VOYAGE_CREATED", f"{voyage_ref} — {vessel_name}")
        st.success(f"✅ Voyage {voyage_ref} created!")
        st.balloons()


# ══════════════════════════════════════════════════════════════════════════════
# LOT MANAGEMENT
# ══════════════════════════════════════════════════════════════════════════════
def page_lot_management():
    st.markdown("## 📦 Lot Management")
    d = st.session_state.data
    voyages = d["voyages"]
    if not voyages:
        st.info("No voyages found.")
        return

    voyage_opts = {vid: f"{v['voyage_ref']} — {v['vessel_name']} ({v['status']})" for vid, v in voyages.items()}
    selected_vid = st.selectbox("Select Voyage", list(voyage_opts.keys()), format_func=lambda x: voyage_opts[x])
    voyage = get_voyage(selected_vid)
    if not voyage:
        return

    st.markdown(f"**{voyage['vessel_name']}** | {voyage['origin_port']} → {voyage['dest_port']} | ETA: {voyage.get('eta_offload','—')} | {status_badge(voyage['status'])}", unsafe_allow_html=True)
    st.markdown("---")
    tabs = st.tabs(["📋 Current Lots", "➕ Add Lot", "✏️ Update Lot"])

    with tabs[0]:
        lots = voyage.get("lots", [])
        if not lots:
            st.info("No lots yet.")
        else:
            for lot in lots:
                cust = d["customers"].get(lot.get("customer_id",""), {})
                prod = d["products"].get(lot.get("product_id",""), {})
                pct  = (lot.get("qty_offloaded",0) / lot["qty_planned"] * 100) if lot["qty_planned"] > 0 else 0
                with st.expander(f"**{lot.get('lot_no','Lot')}** — {cust.get('name','?')} | {prod.get('name','?')} | {lot.get('qty_planned',0):,.0f} {prod.get('unit','BBL')} | {status_badge(lot.get('status','Planned'))}", expanded=False):
                    c1,c2,c3,c4 = st.columns(4)
                    c1.metric("Planned",   f"{lot.get('qty_planned',0):,.2f}")
                    c2.metric("Confirmed", f"{lot.get('qty_confirmed',0):,.2f}")
                    c3.metric("Offloaded", f"{lot.get('qty_offloaded',0):,.2f}")
                    c4.metric("Diverted",  f"{lot.get('qty_diverted',0):,.2f}")
                    st.progress(min(pct/100, 1.0), text=f"{pct:.1f}% offloaded")
                    if lot.get("diversions"):
                        st.markdown("**Diversions:**")
                        for dv in lot["diversions"]:
                            tc = d["customers"].get(dv.get("to_customer_id",""), {})
                            deal = dv.get("new_deal_ref","—") or "—"
                            st.markdown(f"""
                            <div class="diversion-card">
                              🔀 <strong style="color:#1a2236;">{dv.get('qty',0):,.2f} {prod.get('unit','BBL')}</strong>
                              → <strong style="color:#1a2236;">{tc.get('name','?')}</strong> &nbsp;|&nbsp;
                              Deal: <code style="color:#003388; background:#e8eeff; padding:1px 4px; border-radius:3px;">{deal}</code> &nbsp;|&nbsp;
                              <span style="color:#5a4400;">{dv.get('date','?')}</span> &nbsp;|&nbsp;
                              <em style="color:#5a4400;">{dv.get('reason','')}</em>
                            </div>
                            """, unsafe_allow_html=True)
                    if lot.get("history"):
                        with st.expander("Audit History"):
                            for h in reversed(lot["history"]):
                                st.markdown(f"- `{h.get('ts','?')}` — **{h.get('action','?')}**: {h.get('detail','')}")

    with tabs[1]:
        if voyage["status"] == "Complete":
            st.warning("Cannot add lots to a completed voyage.")
        else:
            with st.form("add_lot_form"):
                st.markdown('<div class="section-header">New Lot Details</div>', unsafe_allow_html=True)
                lc1, lc2, lc3 = st.columns(3)
                auto_no   = f"LOT-{len(voyage.get('lots',[]))+1:03d}"
                lot_no    = lc1.text_input("Lot Number", value=auto_no)
                deal_ref  = lc2.text_input("Deal Reference *", placeholder="DEAL-2025-005")
                incoterm  = lc3.selectbox("Incoterm", ["FOB","CIF","CFR","DDP","EXW","DAP"])
                lc4, lc5  = st.columns(2)
                cust_opts = {cid: cd["name"] for cid, cd in d["customers"].items()}
                prod_opts = {pid: pd_["name"] for pid, pd_ in d["products"].items()}
                customer_id = lc4.selectbox("Customer *", list(cust_opts.keys()), format_func=lambda x: cust_opts.get(x,x))
                product_id  = lc5.selectbox("Product *",  list(prod_opts.keys()), format_func=lambda x: prod_opts.get(x,x))
                lc6, lc7, lc8 = st.columns(3)
                qty_planned = lc6.number_input("Planned Qty (BBL) *", min_value=0.01, value=10000.0, step=1000.0)
                price_unit  = lc7.number_input("Price/BBL ($)", min_value=0.0, value=0.0, step=0.0001, format="%.4f")
                bl_qty      = lc8.number_input("B/L Quantity", min_value=0.0, value=0.0, step=1000.0)
                lot_notes   = st.text_area("Lot Notes", height=60)
                submitted   = st.form_submit_button("Add Lot", use_container_width=True)
            if submitted:
                if not deal_ref:
                    st.error("Deal Reference required.")
                else:
                    new_lot = {
                        "lot_id": str(uuid.uuid4()), "lot_no": lot_no, "deal_ref": deal_ref,
                        "customer_id": customer_id, "product_id": product_id,
                        "qty_planned": qty_planned, "qty_confirmed": 0, "qty_offloaded": 0, "qty_diverted": 0,
                        "price_per_unit": price_unit, "bl_qty": bl_qty, "incoterm": incoterm,
                        "notes": lot_notes, "status": "Planned", "diversions": [],
                        "history": [{"ts": datetime.now().isoformat(), "action": "LOT_CREATED",
                                     "detail": f"Planned qty: {qty_planned:,.2f}"}],
                    }
                    voyage["lots"].append(new_lot)
                    voyage["updated_at"] = datetime.now().isoformat()
                    save_voyage(selected_vid, voyage)
                    log_audit("LOT_ADDED", f"{voyage['voyage_ref']} — {lot_no} — {deal_ref}")
                    st.success(f"✅ {lot_no} added!")
                    st.rerun()

    with tabs[2]:
        lots = voyage.get("lots", [])
        if not lots:
            st.info("No lots to update.")
        else:
            lot_opts = {l["lot_id"]: f"{l['lot_no']} — {d['customers'].get(l.get('customer_id',''),{}).get('name','?')} — {l.get('deal_ref','?')}"
                        for l in lots}
            sel_lot_id = st.selectbox("Select Lot", list(lot_opts.keys()), format_func=lambda x: lot_opts[x])
            lot_idx = next((i for i,l in enumerate(lots) if l["lot_id"]==sel_lot_id), None)
            if lot_idx is None:
                return
            lot = lots[lot_idx]
            st.markdown(f"**Current Status:** {status_badge(lot.get('status','Planned'))}", unsafe_allow_html=True)
            with st.form("update_lot_form"):
                uc1,uc2,uc3 = st.columns(3)
                new_planned   = uc1.number_input("Planned Qty", value=float(lot.get("qty_planned",0)), step=1000.0)
                new_confirmed = uc2.number_input("Confirmed Qty (B/L)", value=float(lot.get("qty_confirmed",0)), step=1000.0)
                new_offloaded = uc3.number_input("Qty Offloaded", value=float(lot.get("qty_offloaded",0)), step=1000.0)
                uc4,uc5 = st.columns(2)
                new_price  = uc4.number_input("Price/BBL ($)", value=float(lot.get("price_per_unit",0)), step=0.0001, format="%.4f")
                statuses   = ["Planned","Confirmed","Loading","In Transit","Partial Offload","Complete"]
                cur_status = lot.get("status","Planned")
                new_status = uc5.selectbox("Lot Status", statuses, index=statuses.index(cur_status) if cur_status in statuses else 0)
                change_reason = st.text_area("Change Reason *", height=60)
                upd = st.form_submit_button("💾 Save Updates", use_container_width=True)
            if upd:
                if not change_reason:
                    st.error("Change reason is required.")
                else:
                    lot.setdefault("history",[]).append({
                        "ts": datetime.now().isoformat(), "action": "LOT_UPDATED",
                        "detail": f"planned:{lot['qty_planned']}->{new_planned} | confirmed:{lot['qty_confirmed']}->{new_confirmed} | offloaded:{lot['qty_offloaded']}->{new_offloaded} | {change_reason}",
                    })
                    lot.update({"qty_planned":new_planned,"qty_confirmed":new_confirmed,
                                "qty_offloaded":new_offloaded,"price_per_unit":new_price,"status":new_status})
                    voyage["lots"][lot_idx] = lot
                    voyage["updated_at"] = datetime.now().isoformat()
                    save_voyage(selected_vid, voyage)
                    log_audit("LOT_UPDATED", f"{voyage['voyage_ref']} — {lot['lot_no']} — {change_reason}")
                    st.success("✅ Lot updated.")
                    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PRODUCT DIVERSION
# ══════════════════════════════════════════════════════════════════════════════
def page_diversion():
    st.markdown("## 🔀 Product Diversion")
    st.markdown('<div class="alert-warning">Re-route product from the original deal customer to a different customer. All diversions are permanently audited.</div>', unsafe_allow_html=True)
    d = st.session_state.data
    voyages = d["voyages"]
    if not voyages:
        st.info("No voyages found.")
        return

    voyage_opts = {vid: f"{v['voyage_ref']} — {v['vessel_name']} ({v['status']})"
                   for vid, v in voyages.items() if v["status"] != "Complete"}
    if not voyage_opts:
        st.info("No active voyages available for diversion.")
        return

    selected_vid = st.selectbox("Select Voyage", list(voyage_opts.keys()), format_func=lambda x: voyage_opts[x])
    voyage = get_voyage(selected_vid)
    lots   = voyage.get("lots", [])
    active_lots = [l for l in lots if l.get("status") not in ("Complete",) and l.get("qty_planned",0) > 0]
    if not active_lots:
        st.info("No active lots available.")
        return

    lot_opts = {l["lot_id"]: f"{l['lot_no']} — {d['customers'].get(l.get('customer_id',''),{}).get('name','?')} — {l.get('deal_ref','?')} (avail: {max(0,l.get('qty_planned',0)-l.get('qty_offloaded',0)-l.get('qty_diverted',0)):,.0f})"
                for l in active_lots}
    sel_lot_id = st.selectbox("Select Lot to Divert", list(lot_opts.keys()), format_func=lambda x: lot_opts[x])
    lot_idx = next((i for i,l in enumerate(lots) if l["lot_id"]==sel_lot_id), None)
    if lot_idx is None:
        return
    lot = lots[lot_idx]

    orig_cust = d["customers"].get(lot.get("customer_id",""), {})
    prod      = d["products"].get(lot.get("product_id",""), {})
    available = max(0, lot.get("qty_planned",0) - lot.get("qty_offloaded",0) - lot.get("qty_diverted",0))

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Original Customer", orig_cust.get("name","—"))
    c2.metric("Product", prod.get("name","—"))
    c3.metric("Planned Qty", f"{lot.get('qty_planned',0):,.2f}")
    c4.metric("Available", f"{available:,.2f}")
    st.markdown("---")

    with st.form("diversion_form"):
        dc1,dc2,dc3 = st.columns(3)
        other_custs = {cid: cd["name"] for cid, cd in d["customers"].items() if cid != lot.get("customer_id")}
        if not other_custs:
            st.warning("No other customers available.")
            st.form_submit_button("Submit Diversion", disabled=True)
        else:
            to_customer_id = dc1.selectbox("Divert To Customer *", list(other_custs.keys()), format_func=lambda x: other_custs[x])
            divert_qty     = dc2.number_input("Qty to Divert (BBL) *", min_value=0.01,
                                               max_value=float(available) if available > 0 else 0.01,
                                               value=min(10000.0, available) if available > 0 else 0.01, step=1000.0)
            divert_date    = dc3.date_input("Diversion Date", value=date.today())
            dd1, dd2 = st.columns(2)
            divert_reason  = dd1.text_area("Business Justification *", height=80)
            new_deal_ref   = dd2.text_input("New Deal Reference *", placeholder="DEAL-2025-NEW")
            new_price      = st.number_input("Revised Price/BBL (0 = keep original)", min_value=0.0, value=0.0, step=0.0001, format="%.4f")
            submitted = st.form_submit_button("🔀 Execute Diversion", use_container_width=True)

    if submitted:
        if not divert_reason:
            st.error("Business justification required.")
        elif divert_qty > available:
            st.error(f"Cannot divert {divert_qty:,.2f} — only {available:,.2f} available.")
        else:
            dv_id = str(uuid.uuid4())
            dv_record = {
                "diversion_id":     dv_id,
                "from_customer_id": lot["customer_id"],
                "to_customer_id":   to_customer_id,
                "qty":              divert_qty,
                "date":             str(divert_date),
                "reason":           divert_reason,
                "new_deal_ref":     new_deal_ref,
                "new_price":        new_price if new_price > 0 else lot.get("price_per_unit", 0),
                "created_at":       datetime.now().isoformat(),
            }
            lot.setdefault("diversions", []).append(dv_record)
            lot["qty_diverted"] = lot.get("qty_diverted", 0) + divert_qty
            lot.setdefault("history", []).append({
                "ts": datetime.now().isoformat(), "action": "DIVERSION",
                "detail": f"{divert_qty:,.2f} BBL → {other_custs[to_customer_id]} | deal:{new_deal_ref} | {divert_reason}",
            })
            voyage["lots"][lot_idx] = lot
            voyage["updated_at"] = datetime.now().isoformat()
            save_voyage(selected_vid, voyage)
            log_audit("DIVERSION_EXECUTED", f"{voyage['voyage_ref']} — {lot['lot_no']} — {divert_qty:,.2f} BBL → {other_custs[to_customer_id]}")
            st.success(f"✅ Diversion complete: {divert_qty:,.2f} BBL → {other_custs[to_customer_id]}")
            st.markdown(f'<div class="alert-success">Diversion ID: <code style="color:#003322; background:#d0f0e0; padding:1px 5px; border-radius:3px;">{dv_id}</code></div>', unsafe_allow_html=True)
            st.rerun()

    if lot.get("diversions"):
        st.markdown("---")
        st.markdown("### Diversion History — This Lot")
        drows = []
        for dv in lot["diversions"]:
            fc = d["customers"].get(dv.get("from_customer_id",""), {})
            tc = d["customers"].get(dv.get("to_customer_id",""), {})
            drows.append({
                "Date": dv.get("date"), "From": fc.get("name","—"), "To": tc.get("name","—"),
                "Qty (BBL)": f"{dv.get('qty',0):,.2f}", "New Deal Ref": dv.get("new_deal_ref","—"),
                "Price/BBL": f"${dv.get('new_price',0):,.4f}", "Reason": dv.get("reason","—"),
            })
        st.dataframe(pd.DataFrame(drows), use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# ANALYTICS
# ══════════════════════════════════════════════════════════════════════════════
def page_analytics():
    st.markdown("## 📈 Analytics & Reporting")
    d = st.session_state.data
    voyages = d["voyages"]
    if not voyages:
        st.info("No data.")
        return

    all_lots = []
    for vid, v in voyages.items():
        for lot in v.get("lots", []):
            cust = d["customers"].get(lot.get("customer_id",""), {})
            prod = d["products"].get(lot.get("product_id",""), {})
            all_lots.append({
                "voyage_ref": v.get("voyage_ref"), "vessel_name": v.get("vessel_name"),
                "voyage_status": v.get("status"),
                "customer": cust.get("name","Unknown"), "product": prod.get("name","Unknown"),
                "category": prod.get("category","Unknown"),
                "qty_planned": lot.get("qty_planned",0), "qty_offloaded": lot.get("qty_offloaded",0),
                "qty_diverted": lot.get("qty_diverted",0),
                "value": lot.get("qty_planned",0) * lot.get("price_per_unit",0),
                "lot_status": lot.get("status","Planned"),
            })
    if not all_lots:
        st.info("No lots found.")
        return
    df = pd.DataFrame(all_lots)

    tab1, tab2, tab3, tab4 = st.tabs(["📦 Volume", "👥 Customers", "🔀 Diversions", "📋 Audit Log"])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="section-header">Volume by Product</div>', unsafe_allow_html=True)
            grp = df.groupby("product")["qty_planned"].sum().reset_index()
            fig = px.bar(grp, x="product", y="qty_planned", color_discrete_sequence=["#0055cc"],
                          labels={"qty_planned":"Planned BBL","product":"Product"})
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               font_color="#1a2236", height=300,
                               xaxis=dict(gridcolor="#dde4f0", color="#1a2236"),
                               yaxis=dict(gridcolor="#dde4f0", color="#1a2236"))
            st.plotly_chart(fig, use_container_width=True)
        with c2:
            st.markdown('<div class="section-header">Offload Performance (%)</div>', unsafe_allow_html=True)
            perf = df[df["qty_planned"]>0].copy()
            perf["pct"] = perf["qty_offloaded"] / perf["qty_planned"] * 100
            grp2 = perf.groupby("voyage_ref")["pct"].mean().reset_index()
            fig2 = px.bar(grp2, x="voyage_ref", y="pct", color_discrete_sequence=["#00aa55"],
                           labels={"pct":"% Offloaded","voyage_ref":"Voyage"}, range_y=[0,110])
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                font_color="#1a2236", height=300,
                                xaxis=dict(gridcolor="#dde4f0", color="#1a2236"),
                                yaxis=dict(gridcolor="#dde4f0", color="#1a2236"))
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        st.markdown('<div class="section-header">Volume by Customer</div>', unsafe_allow_html=True)
        cgrp = df.groupby("customer")[["qty_planned","qty_offloaded"]].sum().reset_index()
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(name="Planned",   x=cgrp["customer"], y=cgrp["qty_planned"],   marker_color="#0055cc"))
        fig3.add_trace(go.Bar(name="Offloaded", x=cgrp["customer"], y=cgrp["qty_offloaded"], marker_color="#00aa55"))
        fig3.update_layout(barmode="group", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#1a2236", height=320,
            xaxis=dict(gridcolor="#dde4f0", color="#1a2236"),
            yaxis=dict(gridcolor="#dde4f0", color="#1a2236"),
            legend=dict(font=dict(color="#1a2236")))
        st.plotly_chart(fig3, use_container_width=True)

    with tab3:
        st.markdown('<div class="section-header">All Diversions Across Voyages</div>', unsafe_allow_html=True)
        drows = []
        for vid, v in voyages.items():
            for lot in v.get("lots", []):
                if not lot.get("diversions"):
                    continue
                prod = d["products"].get(lot.get("product_id",""), {})
                oc   = d["customers"].get(lot.get("customer_id",""), {})
                for dv in lot["diversions"]:
                    tc = d["customers"].get(dv.get("to_customer_id",""), {})
                    drows.append({
                        "Voyage":        v.get("voyage_ref"),
                        "Lot":           lot.get("lot_no"),
                        "Product":       prod.get("name","—"),
                        "Original Deal": lot.get("deal_ref","—"),
                        "New Deal Ref":  dv.get("new_deal_ref","—"),
                        "From":          oc.get("name","—"),
                        "To":            tc.get("name","—"),
                        "Qty (BBL)":     f"{dv.get('qty',0):,.2f}",
                        "Price/BBL":     f"${dv.get('new_price',0):,.4f}",
                        "Value ($)":     f"${dv.get('qty',0)*dv.get('new_price',0):,.2f}",
                        "Date":          dv.get("date","—"),
                        "Reason":        dv.get("reason","—"),
                    })
        if drows:
            st.dataframe(pd.DataFrame(drows), use_container_width=True, hide_index=True)
            total_div_qty = sum(float(r["Qty (BBL)"].replace(",","")) for r in drows)
            st.markdown(f'<div class="alert-info">Total diverted across all voyages: <b>{total_div_qty:,.0f} BBL</b> across <b>{len(drows)}</b> diversion events</div>', unsafe_allow_html=True)
        else:
            st.info("No diversions recorded yet.")

    with tab4:
        st.markdown('<div class="section-header">System Audit Log</div>', unsafe_allow_html=True)
        audit = d.get("audit_log", [])
        if audit:
            st.dataframe(pd.DataFrame(list(reversed(audit))), use_container_width=True, hide_index=True)
        else:
            st.info("No audit events yet.")


# ══════════════════════════════════════════════════════════════════════════════
# EDIT VOYAGE
# ══════════════════════════════════════════════════════════════════════════════
def render_edit_voyage(vid):
    voyage = get_voyage(vid)
    if not voyage:
        st.error("Voyage not found.")
        return
    with st.form(f"edit_voyage_{vid}"):
        c1,c2,c3 = st.columns(3)
        vessel_name = c1.text_input("Vessel Name", value=voyage.get("vessel_name",""))
        voyage_ref  = c2.text_input("Voyage Reference", value=voyage.get("voyage_ref",""))
        status      = c3.selectbox("Status", VOYAGE_STATUSES, index=VOYAGE_STATUSES.index(voyage.get("status","Planned")))
        c4,c5,c6 = st.columns(3)
        origin_port = c4.text_input("Origin Port", value=voyage.get("origin_port",""))
        dest_port   = c5.text_input("Destination Port", value=voyage.get("dest_port",""))
        terminal    = c6.text_input("Terminal / Berth", value=voyage.get("terminal",""))
        c7,c8,c9 = st.columns(3)
        try:
            el = date.fromisoformat(voyage.get("eta_load",  str(date.today())))
            ed = date.fromisoformat(voyage.get("eta_depart",str(date.today())))
            eo = date.fromisoformat(voyage.get("eta_offload",str(date.today())))
        except:
            el = ed = eo = date.today()
        eta_load    = c7.date_input("ETA Loading",   value=el)
        eta_depart  = c8.date_input("ETA Departure", value=ed)
        eta_offload = c9.date_input("ETA Offload",   value=eo)
        notes         = st.text_area("Notes", value=voyage.get("notes",""), height=80)
        change_reason = st.text_input("Change Reason *", placeholder="Why is this being updated?")
        save_btn = st.form_submit_button("💾 Save Changes", use_container_width=True)
    if save_btn:
        if not change_reason:
            st.error("Change reason required.")
        else:
            voyage.update({
                "vessel_name": vessel_name, "voyage_ref": voyage_ref,
                "origin_port": origin_port, "dest_port": dest_port, "terminal": terminal,
                "eta_load": str(eta_load), "eta_depart": str(eta_depart), "eta_offload": str(eta_offload),
                "status": status, "notes": notes, "updated_at": datetime.now().isoformat(),
            })
            if status == "Complete" and not voyage.get("completed_at"):
                voyage["completed_at"] = datetime.now().isoformat()
            save_voyage(vid, voyage)
            log_audit("VOYAGE_UPDATED", f"{voyage_ref} — {change_reason}")
            st.success("Voyage updated.")
            del st.session_state["edit_voyage_id"]
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# REFERENCE DATA
# ══════════════════════════════════════════════════════════════════════════════
def page_reference_data():
    st.markdown("## ⚙️ Reference Data")
    d = st.session_state.data
    tabs = st.tabs(["👥 Customers", "📦 Products"])

    with tabs[0]:
        st.markdown('<div class="section-header">Customer Registry</div>', unsafe_allow_html=True)
        if d["customers"]:
            crows = [{"ID": cid, "Name": c["name"], "Contact": c.get("contact",""), "Location": c.get("location","")}
                     for cid, c in d["customers"].items()]
            st.dataframe(pd.DataFrame(crows), use_container_width=True, hide_index=True)
        st.markdown("---")
        with st.form("add_customer"):
            st.markdown("**Add New Customer**")
            cc1, cc2 = st.columns(2)
            c_name    = cc1.text_input("Company Name *")
            c_contact = cc2.text_input("Contact Email")
            c_loc     = st.text_input("Location")
            if st.form_submit_button("Add Customer"):
                if not c_name:
                    st.error("Name required.")
                else:
                    cid = f"C{len(d['customers'])+1:03d}"
                    d["customers"][cid] = {"name": c_name, "contact": c_contact, "location": c_loc}
                    save_data(d)
                    log_audit("CUSTOMER_ADDED", c_name)
                    st.success(f"Customer {c_name} added (ID: {cid})")
                    st.rerun()

    with tabs[1]:
        st.markdown('<div class="section-header">Product Catalog</div>', unsafe_allow_html=True)
        if d["products"]:
            prows = [{"ID": pid, "Name": p["name"], "Unit": p.get("unit","BBL"), "Category": p.get("category","")}
                     for pid, p in d["products"].items()]
            st.dataframe(pd.DataFrame(prows), use_container_width=True, hide_index=True)
        st.markdown("---")
        with st.form("add_product"):
            st.markdown("**Add New Product**")
            pc1, pc2, pc3 = st.columns(3)
            p_name = pc1.text_input("Product Name *")
            p_unit = pc2.selectbox("Unit", ["BBL","MT","m³","LT","ST","KL"])
            p_cat  = pc3.text_input("Category", placeholder="Fuel, Distillate, LPG...")
            if st.form_submit_button("Add Product"):
                if not p_name:
                    st.error("Name required.")
                else:
                    pid = f"P{len(d['products'])+1:03d}"
                    d["products"][pid] = {"name": p_name, "unit": p_unit, "category": p_cat}
                    save_data(d)
                    log_audit("PRODUCT_ADDED", p_name)
                    st.success(f"Product {p_name} added.")
                    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════
def main():
    init_session()
    nav = render_sidebar()
    if nav == "📊 Dashboard":           page_dashboard()
    elif nav == "🚢 Voyages":           page_voyages()
    elif nav == "➕ New Voyage":         page_new_voyage()
    elif nav == "📦 Lot Management":    page_lot_management()
    elif nav == "🔀 Product Diversion": page_diversion()
    elif nav == "📈 Analytics":         page_analytics()
    elif nav == "⚙️ Reference Data":    page_reference_data()

if __name__ == "__main__":
    main()
