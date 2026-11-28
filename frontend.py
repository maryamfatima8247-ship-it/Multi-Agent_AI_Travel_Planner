import os
import html
import time
import glob
import streamlit as st
from datetime import datetime, date
from langchain_core.messages import HumanMessage
from main import app  

# PAGE CONFIG

st.set_page_config(
    page_title="AI Travel Booking System",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",  # control panel now lives on the RIGHT
)

SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "travel_plans")
os.makedirs(SAVE_DIR, exist_ok=True)


# THEME  — deep forest green shell, champagne-gold accent,
#          ivory text on dark, near-black ink on light result cards

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@300;400;500;600;700&display=swap');

:root{
    --bg:        #06100b;   /* deepest green-black */
    --surface:   #0b1a12;   /* panels */
    --surface-2: #10261a;   /* raised */
    --line:      #1c3a29;   /* borders */
    --emerald:   #2f9e6b;   /* primary */
    --emerald-hi:#46c28a;   /* hover / glow */
    --gold:      #c9a95c;   /* premium accent */
    --ivory:     #eaf2ec;   /* text on dark */
    --mist:      #93b3a1;   /* secondary text on dark */
    --paper:     #eef3ec;   /* light result cards */
    --ink:       #0a120d;   /* near-black text on light */
    --ink-soft:  #2b3a31;
}

html, body, .stApp{
    font-family:'Inter',sans-serif;
    background:
        radial-gradient(1200px 500px at 15% -10%, rgba(47,158,107,.16), transparent 60%),
        radial-gradient(900px 500px at 100% 0%, rgba(201,169,92,.07), transparent 55%),
        var(--bg);
    color:var(--ivory);
}
.block-container{ padding-top:1.4rem; padding-bottom:4rem; max-width:1380px; }

/* hide Streamlit chrome + the old left sidebar entirely */
#MainMenu, footer, header{ visibility:hidden; }
section[data-testid="stSidebar"], [data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"]{ display:none !important; }

h1,h2,h3{ font-family:'Fraunces',serif !important; color:var(--ivory) !important; letter-spacing:-.01em; }

/* ── Hero ── */
.hero{
    position:relative; border-radius:22px; overflow:hidden; height:300px;
    border:1px solid var(--line); margin-bottom:1.4rem;
    box-shadow:0 30px 60px -30px rgba(0,0,0,.8);
}
.hero img{
    position:absolute; inset:0; width:100%; height:100%; object-fit:cover;
    filter:saturate(.7) brightness(.45);
}
.hero::after{
    content:""; position:absolute; inset:0;
    background:linear-gradient(100deg, rgba(6,16,11,.95) 8%, rgba(11,40,26,.55) 55%, rgba(6,16,11,.25) 100%);
}
.hero-inner{
    position:relative; z-index:2; height:100%; padding:2.4rem 2.8rem;
    display:flex; flex-direction:column; justify-content:center; align-items:flex-start;
}
.hero-badge{
    border:1px solid rgba(201,169,92,.55); color:var(--gold);
    background:rgba(201,169,92,.08);
    font-size:.78rem; font-weight:600; padding:.3rem .85rem; border-radius:999px; margin-bottom:1rem;
}
.hero-title{
    font-family:'Fraunces',serif; font-size:3rem; font-weight:600; line-height:1.1;
    color:var(--ivory); margin:0 0 .7rem;
}
.hero-sub{ color:#b9d0c2; font-size:1.02rem; max-width:560px; line-height:1.6; }
.hero-stats{ display:flex; gap:2rem; margin-top:1.4rem; }
.hero-stats div{ font-size:.82rem; color:var(--mist); }
.hero-stats b{ display:block; font-family:'Fraunces',serif; font-size:1.4rem; color:var(--gold); font-weight:600; }

/* ── Generic panel ── */
.panel{
    background:linear-gradient(180deg, var(--surface-2), var(--surface));
    border:1px solid var(--line); border-radius:18px; padding:1.2rem 1.3rem; margin-bottom:1rem;
}
.panel-title{
    font-family:'Fraunces',serif; font-size:1.08rem; color:var(--ivory); font-weight:600; margin-bottom:.15rem;
}
.panel-sub{ color:var(--mist); font-size:.82rem; margin-bottom:.8rem; }

.sec-head{
    display:flex; align-items:center; gap:.6rem; margin:2rem 0 .9rem; padding-bottom:.55rem;
    border-bottom:1px solid var(--line);
}
.sec-head span{ font-family:'Fraunces',serif; font-size:1.3rem; font-weight:600; color:var(--ivory); }

/* ── Destination tiles ── */
.dest{
    position:relative; height:104px; border-radius:14px; overflow:hidden; border:1px solid var(--line);
}
.dest img{ width:100%; height:100%; object-fit:cover; filter:saturate(.8) brightness(.6); transition:transform .5s ease; }
.dest:hover img{ transform:scale(1.06); }
.dest div{
    position:absolute; left:0; right:0; bottom:0; padding:.5rem .7rem;
    background:linear-gradient(0deg, rgba(4,12,8,.9), transparent);
    font-weight:600; font-size:.86rem; color:#fff;
}

/* ── Buttons ── */
div[data-testid="stButton"] > button{
    background:var(--surface-2) !important; color:var(--ivory) !important;
    border:1px solid var(--line) !important; border-radius:12px !important;
    font-weight:500 !important; font-size:.86rem !important; width:100%;
    padding:.55rem .6rem !important; transition:all .2s ease !important;
}
div[data-testid="stButton"] > button:hover{
    border-color:var(--emerald-hi) !important; color:#fff !important;
    background:#143124 !important; transform:translateY(-1px);
}
div[data-testid="stButton"] > button:focus-visible{ outline:2px solid var(--gold) !important; outline-offset:2px; }

/* primary generate button (keyed container) */
.st-key-generate_btn button{
    background:linear-gradient(135deg,#2f9e6b 0%,#1f7a52 55%,#155a3b 100%) !important;
    color:#fff !important; border:1px solid rgba(201,169,92,.5) !important;
    font-size:1.08rem !important; font-weight:700 !important; padding:.95rem 1rem !important;
    box-shadow:0 0 28px rgba(47,158,107,.35), 0 8px 24px rgba(0,0,0,.45) !important;
}
.st-key-generate_btn button:hover{
    box-shadow:0 0 44px rgba(70,194,138,.55), 0 10px 28px rgba(0,0,0,.5) !important;
    background:linear-gradient(135deg,#3cb57d 0%,#258c5f 55%,#1a6b46 100%) !important;
}

/* ── Inputs ── */
.stTextArea textarea, .stTextInput input, .stNumberInput input, .stDateInput input{
    background:#071710 !important; color:var(--ivory) !important;
    border:1px solid var(--line) !important; border-radius:12px !important; font-size:.95rem !important;
}
.stTextArea textarea{ resize:none !important; }
.stTextArea textarea:focus, .stTextInput input:focus, .stNumberInput input:focus{
    border-color:var(--emerald-hi) !important; box-shadow:0 0 0 2px rgba(70,194,138,.2) !important;
}
.stTextArea textarea::placeholder, .stTextInput input::placeholder{ color:#4f7060 !important; }
[data-baseweb="select"] > div{
    background:#071710 !important; border:1px solid var(--line) !important; border-radius:12px !important; color:var(--ivory) !important;
}
[data-baseweb="select"] *{ color:var(--ivory) !important; }
[data-baseweb="tag"]{ background:#17402c !important; }
[data-baseweb="popover"] *{ background-color:#0b1a12 !important; color:var(--ivory) !important; }
.stTextInput label, .stTextArea label, .stSelectbox label, .stNumberInput label,
.stMultiSelect label, .stSlider label, .stDateInput label, .stCheckbox label, .stToggle label{
    color:var(--mist) !important; font-size:.84rem !important; font-weight:500 !important;
}
.stSlider [data-baseweb="slider"] div[role="slider"]{ background:var(--gold) !important; }
.stCheckbox span, .stToggle span{ color:var(--ivory) !important; }

/* ── Pipeline tracker ── */
.pipe{ display:flex; flex-direction:column; gap:.45rem; }
.pipe-step{
    display:flex; align-items:center; gap:.7rem; padding:.55rem .75rem; border-radius:12px;
    background:#071710; border:1px solid var(--line); font-size:.88rem; color:var(--mist);
    transition:all .3s ease;
}
.pipe-dot{ width:10px; height:10px; border-radius:50%; background:#26402f; flex-shrink:0; }
.pipe-step.running{ border-color:var(--gold); color:var(--ivory); }
.pipe-step.running .pipe-dot{ background:var(--gold); box-shadow:0 0 12px var(--gold); animation:pulse 1.2s infinite; }
.pipe-step.done{ border-color:#245a3f; color:var(--ivory); }
.pipe-step.done .pipe-dot{ background:var(--emerald-hi); box-shadow:0 0 10px rgba(70,194,138,.7); }
.pipe-time{ margin-left:auto; font-size:.76rem; color:var(--mist); }
@keyframes pulse{ 50%{ opacity:.35; } }
@media (prefers-reduced-motion: reduce){ .pipe-step.running .pipe-dot{ animation:none; } .dest img{ transition:none; } }

/* ── Tech chips ── */
.chip{
    display:inline-block; background:#0a1f15; border:1px solid var(--line); color:#a9c7b6;
    border-radius:999px; padding:.28rem .7rem; margin:0 .3rem .4rem 0; font-size:.78rem;
}

/* ── Metrics ── */
.metric-row{ display:grid; grid-template-columns:repeat(4,1fr); gap:.9rem; margin:1.2rem 0; }
.metric-box{
    background:linear-gradient(180deg,var(--surface-2),var(--surface));
    border:1px solid var(--line); border-radius:14px; padding:1rem 1.1rem;
}
.metric-val{ font-family:'Fraunces',serif; font-size:1.9rem; font-weight:600; color:var(--gold); }
.metric-lbl{ font-size:.82rem; color:var(--mist); margin-top:.1rem; }

/* ── Trip summary ribbon ── */
.ribbon{
    display:flex; flex-wrap:wrap; gap:.5rem; margin:.4rem 0 1rem;
}
.ribbon span{
    background:rgba(201,169,92,.09); border:1px solid rgba(201,169,92,.35); color:#e3d4a6;
    padding:.3rem .8rem; border-radius:999px; font-size:.82rem;
}

/* ── Result cards: pure black with white text ── */
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card){
    background:#000 !important; border-radius:16px; padding:1.6rem 1.8rem;
    border:1px solid var(--line); border-left:5px solid var(--emerald);
    box-shadow:0 18px 40px -22px rgba(0,0,0,.9);
}
.st-key-final_card{ border-left-color:var(--gold) !important; }
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) *{
    color:#fff !important;
}
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) :is(h1,h2,h3,h4){
    color:var(--gold) !important; font-family:'Fraunces',serif !important;
}
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) a{
    color:var(--emerald-hi) !important;
}
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) :is(table,th,td){
    border-color:#2a2a2a !important;
}
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) th{
    background:#10261a !important;
}
:is(.st-key-final_card,.st-key-flight_card,.st-key-hotel_card,.st-key-itin_card,.st-key-history_card) code{
    background:#10261a !important; padding:.1em .4em; border-radius:4px;
}
.st-key-final_card :is(p,li){ line-height:1.8; }

/* ── Sticky right panel: stays in view while the main column scrolls ── */
div[data-testid="stColumn"]:has(.panel-title),
div[data-testid="column"]:has(.panel-title){
    position:sticky; top:1rem; align-self:flex-start;
    height:fit-content; max-height:calc(100vh - 2rem); overflow-y:auto;
    scrollbar-width:thin; scrollbar-color:var(--line) transparent;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"]{ gap:.4rem; border-bottom:1px solid var(--line); }
.stTabs [data-baseweb="tab"]{
    background:transparent; color:var(--mist) !important; border-radius:10px 10px 0 0; padding:.6rem 1.1rem;
}
.stTabs [aria-selected="true"]{ color:var(--gold) !important; background:rgba(201,169,92,.08); }
.stTabs [data-baseweb="tab-highlight"]{ background:var(--gold) !important; }

/* ── Status / alerts / expander ── */
[data-testid="stStatus"], [data-testid="stStatusWidget"], .stExpander{
    background:var(--surface) !important; border:1px solid var(--line) !important; border-radius:12px !important;
}
[data-testid="stStatus"] *, .stExpander *{ color:var(--ivory) !important; }
.stAlert{ background:var(--surface-2) !important; border-radius:12px !important; border:1px solid var(--line) !important; }
.stAlert p, .stAlert div{ color:var(--ivory) !important; }

.stMarkdown p, .stMarkdown li{ color:#d3e3d9; }

/* ── Download buttons ── */
div[data-testid="stDownloadButton"] > button{
    background:linear-gradient(135deg,#1f7a52,#155a3b) !important; color:#fff !important;
    border:1px solid rgba(201,169,92,.45) !important; border-radius:12px !important; font-weight:600 !important;
}
.save-bar{
    background:var(--surface); border:1px solid var(--line); border-radius:12px;
    padding:.8rem 1.1rem; color:var(--mist); font-size:.88rem;
}
.save-bar code{ background:#071710 !important; color:var(--gold) !important; padding:.1em .4em; border-radius:4px; }
hr{ border-color:var(--line) !important; }

@media (max-width: 900px){
    .metric-row{ grid-template-columns:repeat(2,1fr); }
    .hero-title{ font-size:2.1rem; }
}
</style>
""", unsafe_allow_html=True)


# CONSTANTS / STATE

AGENT_ORDER = ["flight_agent", "hotel_agent", "itinerary_agent", "final_agent"]
AGENT_META = {
    "flight_agent":    ("✈️", "Flight Agent"),
    "hotel_agent":     ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent":     ("🧠", "Final Agent"),
}

DESTINATIONS = [
    ("🇯🇵 Tokyo",   "Tokyo",   "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=400&q=70"),
    ("🇫🇷 Paris",   "Paris",   "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=400&q=70"),
    ("🇹🇭 Bangkok", "Bangkok", "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=400&q=70"),
    ("🇮🇹 Rome",    "Rome",    "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=400&q=70"),
    ("🇦🇪 Dubai",   "Dubai",   "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=400&q=70"),
]

QUICK = ["7-day Japan under ₹2L", "Paris trip for 5 days", "Dubai weekend trip", "Bali backpacking 10 days"]

ss = st.session_state
ss.setdefault("trip_query", "")
ss.setdefault("result", None)      # last generated plan survives reruns (e.g. download clicks)
ss.setdefault("viewing_file", None)


def set_query(text: str):
    ss.trip_query = text


def set_destination(city: str):
    ss.trip_query = f"Plan a complete 5-day {city} trip including flights, hotels and sightseeing"



# HELPERS

def pipeline_html(status: dict, times: dict) -> str:
    rows = []
    for node in AGENT_ORDER:
        icon, label = AGENT_META[node]
        s = status.get(node, "pending")
        t = f"<span class='pipe-time'>{times[node]:.1f}s</span>" if node in times else ""
        rows.append(
            f"<div class='pipe-step {s}'><span class='pipe-dot'></span>{icon} {label}{t}</div>"
        )
    return f"<div class='pipe'>{''.join(rows)}</div>"


def build_query(base: str, prefs: dict) -> str:
    """Append optional preferences to the user's text. Original text stays first and intact."""
    if not prefs["use_prefs"]:
        return base
    parts = []
    if prefs["origin"].strip():
        parts.append(f"Departing from: {prefs['origin'].strip()}")
    parts.append(f"Travelers: {prefs['travelers']}")
    if prefs["budget"]:
        parts.append(f"Total budget: ₹{prefs['budget']:,}")
    parts.append(f"Travel style: {prefs['style']}")
    if prefs["interests"]:
        parts.append("Interests: " + ", ".join(prefs["interests"]))
    if prefs["start_date"]:
        parts.append(f"Preferred start date: {prefs['start_date'].strftime('%d %b %Y')}")
    return base.strip() + "\n\nTraveler preferences — " + "; ".join(parts) + "."


def build_markdown(r: dict) -> str:
    return f"""# Travel Plan
**Query:** {r['query']}
**Generated:** {r['generated']}
**User ID:** {r['thread_id']}

---

## ✈️ Flight Information
{r['flight_results'] or 'N/A'}

---

## 🏨 Hotel Information
{r['hotel_results'] or 'N/A'}

---

## 🗓️ Itinerary
{r['itinerary'] or 'N/A'}

---

## 🧠 Final Travel Plan
{r['final_response'] or 'N/A'}

---
*LLM Calls: {r['llm_calls']} · Total time: {r['elapsed']:.1f}s*
"""


def build_html(r: dict) -> str:
    def block(title, body):
        return f"<h2>{title}</h2><pre>{html.escape(body or 'N/A')}</pre>"
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Travel Plan</title>
<style>
body{{font-family:Georgia,serif;max-width:820px;margin:2.5rem auto;color:#0a120d;line-height:1.7;padding:0 1rem}}
h1,h2{{color:#0d3a24}} pre{{white-space:pre-wrap;font-family:inherit;background:#eef3ec;padding:1rem;border-radius:10px;border-left:4px solid #2f9e6b}}
.meta{{color:#4a5d51;font-size:.9rem}}
</style></head><body>
<h1>✈️ Travel Plan</h1>
<p class="meta"><b>Query:</b> {html.escape(r['query'])}<br><b>Generated:</b> {r['generated']}</p>
{block('Flights', r['flight_results'])}{block('Hotels', r['hotel_results'])}
{block('Itinerary', r['itinerary'])}{block('Final Travel Plan', r['final_response'])}
</body></html>"""


def past_plans(limit=8):
    files = sorted(glob.glob(os.path.join(SAVE_DIR, "travel_plan_*.md")), key=os.path.getmtime, reverse=True)
    out = []
    for f in files[:limit]:
        title = os.path.basename(f)
        try:
            with open(f, "r", encoding="utf-8") as fh:
                for line in fh:
                    if line.startswith("**Query:**"):
                        title = line.replace("**Query:**", "").strip()[:48]
                        break
        except OSError:
            pass
        out.append((f, title))
    return out



# LAYOUT — main column (left/centre)  |  control panel (RIGHT)

main_col, panel_col = st.columns([2.7, 1], gap="large")

# ──────────────────────────────── RIGHT PANEL ─────────────────────────────────
with panel_col:
    st.markdown("<div class='panel'><div class='panel-title'>🌍 Your session</div>"
                "<div class='panel-sub'>Your ID keeps travel history across queries.</div></div>",
                unsafe_allow_html=True)
    thread_id = st.text_input("👤 User ID", value="aarohi_user",
                              help="Your session ID — keeps travel history across queries")

    st.markdown("<div class='panel'><div class='panel-title'>🎯 Trip preferences</div>"
                "<div class='panel-sub'>Optional. Added to your request for sharper results.</div></div>",
                unsafe_allow_html=True)
    use_prefs = st.toggle("Include preferences", value=True)
    origin = st.text_input("Departing from", placeholder="e.g. Delhi")
    travelers = st.number_input("Travelers", min_value=1, max_value=12, value=2, step=1)
    apply_budget = st.checkbox("Set a total budget", value=False)
    budget = st.slider("Budget (₹)", 20_000, 1_000_000, 200_000, step=10_000,
                       disabled=not apply_budget, format="₹%d")
    style = st.selectbox("Travel style", ["Balanced", "Budget / backpacker", "Comfort", "Luxury", "Family", "Romantic"])
    interests = st.multiselect("Interests", ["Food", "Culture & history", "Nature", "Adventure",
                                             "Shopping", "Nightlife", "Beaches", "Photography"])
    use_date = st.checkbox("Pick a start date", value=False)
    start_date = st.date_input("Start date", value=date.today(), min_value=date.today(),
                               disabled=not use_date)

    prefs = {
        "use_prefs": use_prefs,
        "origin": origin,
        "travelers": int(travelers),
        "budget": int(budget) if apply_budget else None,
        "style": style,
        "interests": interests,
        "start_date": start_date if use_date else None,
    }

    st.markdown("<div class='panel'><div class='panel-title'>🤖 Agent pipeline</div>"
                "<div class='panel-sub'>Runs in this order, live.</div></div>", unsafe_allow_html=True)
    pipeline_slot = st.empty()
    pipeline_slot.markdown(
        pipeline_html({}, {}) if not ss.result else pipeline_html(
            {n: "done" for n in AGENT_ORDER}, ss.result.get("times", {})),
        unsafe_allow_html=True,
    )

    st.markdown("<div class='panel-title' style='margin-top:1.2rem'>Powered by</div>", unsafe_allow_html=True)
    st.markdown("".join(f"<span class='chip'>{t}</span>" for t in
                        ["🔗 LangGraph", "🧠 Groq · openai-120b", "🐘 PostgreSQL",
                         "🔍 Tavily Search", "✈️ AviationStack"]), unsafe_allow_html=True)

    # Past plans
    history = past_plans()
    if history:
        st.markdown("<div class='panel-title' style='margin-top:1.2rem'>📚 Past plans</div>",
                    unsafe_allow_html=True)
        labels = {f: t for f, t in history}
        choice = st.selectbox("Open a saved plan", options=[None] + [f for f, _ in history],
                              format_func=lambda f: "Select…" if f is None else labels[f],
                              label_visibility="collapsed")
        ss.viewing_file = choice

# ──────────────────────────────── MAIN COLUMN ─────────────────────────────────
with main_col:
    # Hero
    st.markdown("""
    <div class="hero">
        <img src="https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=1400&q=80" alt="airplane above clouds"/>
        <div class="hero-inner">
            <div class="hero-badge">✦ Multi-agent AI system</div>
            <div class="hero-title">✈️ AI Travel Booking System</div>
            <div class="hero-sub">Four specialised agents work together: searching flights and hotels, building your itinerary, and delivering one polished trip plan.</div>
            <div class="hero-stats">
                <div><b>4</b>Specialised agents</div>
                <div><b>Live</b>Flight &amp; hotel data</div>
                <div><b>1 click</b>Full trip plan</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Destinations (now clickable)
    dcols = st.columns(len(DESTINATIONS))
    for col, (label, city, img) in zip(dcols, DESTINATIONS):
        with col:
            st.markdown(f"<div class='dest'><img src='{img}' alt='{city}'/><div>{label}</div></div>",
                        unsafe_allow_html=True)
            st.button(f"Plan {city}", key=f"dest_{city}", on_click=set_destination, args=(city,))

    # Input
    st.markdown("<div class='sec-head'><span>🗺️ Describe your trip</span></div>", unsafe_allow_html=True)

    qcols = st.columns(len(QUICK))
    for qc, label in zip(qcols, QUICK):
        with qc:
            st.button(label, key=f"q_{label}", on_click=set_query, args=(label,))

    user_query = st.text_area(
        "Trip description",
        key="trip_query",
        placeholder="e.g. Plan a complete 7-day Japan trip including flights, hotels and sightseeing under ₹2 lakhs",
        height=110,
        label_visibility="collapsed",
    )

    generate = st.button("🚀  Generate My Travel Plan", key="generate_btn", use_container_width=True)

    
    # AGENT RUN
    
    if generate:
        if not user_query.strip():
            st.warning("Describe your trip first, then press Generate.")
        else:
            full_query = build_query(user_query, prefs)
            config = {"configurable": {"thread_id": thread_id}}
            collected = {"flight_results": "", "hotel_results": "",
                         "itinerary": "", "final_response": "", "llm_calls": 0}
            status, times = {}, {}
            status[AGENT_ORDER[0]] = "running"
            pipeline_slot.markdown(pipeline_html(status, times), unsafe_allow_html=True)

            st.markdown("<div class='sec-head'><span>🤖 Agents at work</span></div>", unsafe_allow_html=True)
            progress = st.progress(0.0, text="Starting agents…")
            t_start = t_node = time.time()
            failed = None
            debug = {}

            try:
                for chunk in app.stream(
                    {
                        "messages": [HumanMessage(content=full_query)],
                        "user_query": full_query,
                        "flight_results": "",
                        "hotel_results": "",
                        "itinerary": "",
                        "llm_calls": 0,
                    },
                    config=config,
                    stream_mode="updates",
                ):
                    for node_name, state_update in chunk.items():
                        icon, label = AGENT_META.get(node_name, ("🔧", node_name))
                        debug[node_name] = {k: len(str(v)) for k, v in (state_update or {}).items()}
                        now = time.time()
                        times[node_name] = now - t_node
                        t_node = now

                        if node_name == "flight_agent":
                            collected["flight_results"] = state_update.get("flight_results", "")
                        elif node_name == "hotel_agent":
                            collected["hotel_results"] = state_update.get("hotel_results", "")
                        elif node_name == "itinerary_agent":
                            collected["itinerary"] = state_update.get("itinerary", "")
                        elif node_name == "final_agent":
                            msgs = state_update.get("messages", [])
                            collected["final_response"] = msgs[-1].content if msgs else ""
                        collected["llm_calls"] = state_update.get("llm_calls", collected["llm_calls"])

                        # live tracker + progress
                        status[node_name] = "done"
                        if node_name in AGENT_ORDER:
                            i = AGENT_ORDER.index(node_name)
                            if i + 1 < len(AGENT_ORDER):
                                status[AGENT_ORDER[i + 1]] = "running"
                            progress.progress((i + 1) / len(AGENT_ORDER),
                                              text=f"{label} finished — {i + 1} of {len(AGENT_ORDER)} agents done")
                        pipeline_slot.markdown(pipeline_html(status, times), unsafe_allow_html=True)

                        with st.status(f"{icon}  {label}", state="complete", expanded=False):
                            st.markdown(f"Completed in **{times[node_name]:.1f}s**.")
            except Exception as e:
                failed = e
                st.error(f"A step failed: {e}. Check your API keys, database connection and network, then try again.")

            if failed is None:
                # Fallback: if a field came back empty from the stream, read it from the saved graph state
                try:
                    snap = app.get_state(config).values or {}
                    for k in ("flight_results", "hotel_results", "itinerary"):
                        if not collected[k] and snap.get(k):
                            collected[k] = snap[k]
                    if not collected["final_response"]:
                        m = snap.get("messages") or []
                        if m:
                            collected["final_response"] = m[-1].content
                except Exception:
                    pass
                progress.progress(1.0, text="All agents finished ✓")
                ts = datetime.now()
                ss.result = {
                    **collected,
                    "query": user_query,
                    "thread_id": thread_id,
                    "generated": ts.strftime("%Y-%m-%d %H:%M:%S"),
                    "elapsed": time.time() - t_start,
                    "times": times,
                    "debug": debug,
                    "prefs_on": prefs["use_prefs"],
                    "prefs": prefs,
                    "filename": f"travel_plan_{ts.strftime('%Y%m%d_%H%M%S')}.md",
                }
                with open(os.path.join(SAVE_DIR, ss.result["filename"]), "w", encoding="utf-8") as f:
                    f.write(build_markdown(ss.result))
                ss.viewing_file = None

    
    # RESULTS  (rendered from session_state so downloads don't wipe the page)
    
    # A saved plan opened from the right panel
    if ss.viewing_file:
        st.markdown("<div class='sec-head'><span>📚 Saved plan</span></div>", unsafe_allow_html=True)
        try:
            with open(ss.viewing_file, "r", encoding="utf-8") as fh:
                saved_md = fh.read()
            with st.container(key="history_card"):
                st.markdown(saved_md)
            st.download_button("⬇️ Download this plan", data=saved_md,
                               file_name=os.path.basename(ss.viewing_file), mime="text/markdown")
        except OSError:
            st.warning("That file could not be opened.")

    r = ss.result
    if r and not ss.viewing_file:
        st.markdown("<div class='sec-head'><span>🧳 Your trip</span></div>", unsafe_allow_html=True)

        # Summary ribbon
        ribbon = [f"“{r['query'][:70]}{'…' if len(r['query']) > 70 else ''}”"]
        if r.get("prefs_on"):
            p = r["prefs"]
            ribbon.append(f"👥 {p['travelers']} traveler{'s' if p['travelers'] > 1 else ''}")
            if p["origin"].strip():
                ribbon.append(f"🛫 from {p['origin'].strip()}")
            if p["budget"]:
                ribbon.append(f"💰 ₹{p['budget']:,}")
            ribbon.append(f"✨ {p['style']}")
            ribbon += [f"• {i}" for i in p["interests"]]
        st.markdown("<div class='ribbon'>" + "".join(f"<span>{html.escape(x)}</span>" for x in ribbon) + "</div>",
                    unsafe_allow_html=True)

        # Metrics
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-box"><div class="metric-val">4</div><div class="metric-lbl">Agents run</div></div>
            <div class="metric-box"><div class="metric-val">{r['llm_calls']}</div><div class="metric-lbl">LLM calls</div></div>
            <div class="metric-box"><div class="metric-val">{r['elapsed']:.0f}s</div><div class="metric-lbl">Total time</div></div>
            <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
        </div>
        """, unsafe_allow_html=True)



# RESULTS — CLEAN FINAL OUTPUT + DOWNLOAD ONLY


# Open a saved plan
if ss.viewing_file:
    st.markdown(
        "<div class='sec-head'><span>📚 Saved Travel Plan</span></div>",
        unsafe_allow_html=True
    )

    try:
        with open(ss.viewing_file, "r", encoding="utf-8") as fh:
            saved_md = fh.read()

        with st.container(key="history_card"):
            st.markdown(saved_md)

        st.download_button(
            "⬇️ Download Travel Plan",
            data=saved_md,
            file_name=os.path.basename(ss.viewing_file),
            mime="text/markdown",
            use_container_width=True
        )

    except OSError:
        st.warning("The saved plan could not be opened.")


# Display generated result
r = ss.result

if r and not ss.viewing_file:

    st.markdown(
        "<div class='sec-head'><span>🧳 Your Travel Plan</span></div>",
        unsafe_allow_html=True
    )

    # Trip summary
    ribbon = [
        f"✈️ {r['query'][:70]}"
    ]

    if r.get("prefs_on"):
        p = r["prefs"]

        ribbon.append(
            f"👥 {p['travelers']} Travelers"
        )

        if p["origin"].strip():
            ribbon.append(f"🛫 From {p['origin']}")

        if p["budget"]:
            ribbon.append(f"💰 ₹{p['budget']:,}")

        ribbon.append(f"✨ {p['style']}")

        ribbon.extend(
            [f"• {interest}" for interest in p["interests"]]
        )

    st.markdown(
        "<div class='ribbon'>" +
        "".join(
            f"<span>{html.escape(item)}</span>"
            for item in ribbon
        ) +
        "</div>",
        unsafe_allow_html=True
    )

    # Trip metrics
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-box">
            <div class="metric-val">4</div>
            <div class="metric-lbl">Agents configured</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{r['llm_calls']}</div>
            <div class="metric-lbl">LLM Calls</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">{r['elapsed']:.1f}s</div>
            <div class="metric-lbl">Generation Time</div>
        </div>
        <div class="metric-box">
            <div class="metric-val">✓</div>
            <div class="metric-lbl">Completed</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Final travel plan only
    st.markdown(
        "<div class='sec-head'><span>🧠 Your Complete Travel Plan</span></div>",
        unsafe_allow_html=True
    )

    final_output = r.get("final_response", "").strip()

    if final_output:
        with st.container(key="final_card"):
            st.markdown(final_output)
    else:
        st.warning(
            "No final travel plan was generated. "
            "Please check your application logs and try again."
        )

    # Download section only
    st.markdown(
        "<div class='sec-head'><span>📥 Download Your Travel Plan</span></div>",
        unsafe_allow_html=True
    )

    md_content = build_markdown(r)
    html_content = build_html(r)

    d1, d2 = st.columns(2)

    with d1:
        st.download_button(
            "⬇️ Download Markdown",
            data=md_content,
            file_name=r["filename"],
            mime="text/markdown",
            use_container_width=True
        )

    with d2:
        st.download_button(
            "🖨️ Download Printable HTML",
            data=html_content,
            file_name=r["filename"].replace(".md", ".html"),
            mime="text/html",
            use_container_width=True
        )

    st.markdown(
        f"""
        <div class='save-bar'>
            📁 Automatically saved to:
            <code>travel_plans/{html.escape(r['filename'])}</code>
        </div>
        """,
        unsafe_allow_html=True
    )
