import html
import time

import streamlit as st

# ─────────────────────────────────────────────────────────────
#  config
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="vibe_check.exe",
    page_icon="🖤",
    layout="centered",
    initial_sidebar_state="collapsed",
)

CREATURES = ["Vampire", "Werewolf", "Fallen Angel", "Ghost / Phantom"]
HANGOUTS = [
    "Late-night drive + good playlist",
    "Coffee / thrift run",
    "Gaming / arcade",
    "Just vibing & talking",
]

# Short flavor line shown on the reveal card for each pick
CREATURE_READOUT = {
    "Vampire": "nocturnal. elegant. probably judges everyone's music taste.",
    "Werewolf": "loyal, chaotic, and a little dangerous once a month.",
    "Fallen Angel": "too cool for heaven. respectable.",
    "Ghost / Phantom": "mysterious. shows up, vanishes, leaves everyone wondering.",
}

# How each hangout reads inside the final sentence
HANGOUT_PHRASE = {
    "Late-night drive + good playlist": "a late-night drive with a good playlist",
    "Coffee / thrift run": "a coffee or thrift run",
    "Gaming / arcade": "hitting an arcade or gaming",
    "Just vibing & talking": "just hanging out and talking",
}

# ─────────────────────────────────────────────────────────────
#  styles
# ─────────────────────────────────────────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #0e0e11;
    --card: #18181d;
    --border: #2e2e38;
    --text: #f0f0f5;
    --muted: #8a8a99;
    --crimson: #dc2626;
    --violet: #8b5cf6;
}

/* ---------- hide streamlit chrome ---------- */
#MainMenu, footer, header,
header[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
.stDeployButton, .viewerBadge_container__1QSob {
    display: none !important;
    visibility: hidden !important;
}

/* ---------- base ---------- */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Space Grotesk', system-ui, sans-serif;
}
.stApp {
    background:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(139,92,246,0.10), transparent 70%),
        radial-gradient(ellipse 60% 40% at 50% 110%, rgba(220,38,38,0.08), transparent 70%),
        var(--bg) !important;
}
.block-container {
    max-width: 460px !important;
    padding: 2.5rem 1.1rem 3rem !important;
}
p, span, label, div { color: var(--text); }

/* ---------- cards ---------- */
.card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.6rem 1.4rem;
    margin-bottom: 1.2rem;
    position: relative;
    animation: fadeUp .6s ease both;
}
.card.accent { border-color: rgba(139,92,246,0.45); box-shadow: 0 0 40px -12px rgba(139,92,246,0.35); }

.mono {
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: .78rem;
    letter-spacing: .04em;
    color: var(--muted);
}
.mono .hl { color: var(--violet); }
.mono .red { color: var(--crimson); }

.title {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1.75rem;
    line-height: 1.15;
    margin: .6rem 0 .5rem;
    letter-spacing: -.02em;
}
.sub { color: var(--muted); font-size: .95rem; line-height: 1.55; margin: 0; }

.cursor::after {
    content: "_";
    color: var(--crimson);
    animation: blink 1s steps(1) infinite;
    margin-left: 2px;
}

/* ---------- question labels ---------- */
.q-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: .8rem;
    color: var(--violet);
    margin: 1.2rem 0 .15rem;
}
.q-text { font-weight: 600; font-size: 1.1rem; margin-bottom: .5rem; }

/* ---------- radio buttons as tappable tiles ---------- */
div[role="radiogroup"] { gap: .5rem !important; flex-direction: column !important; }
div[role="radiogroup"] > label {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: .85rem 1rem !important;
    margin: 0 !important;
    width: 100% !important;
    transition: border-color .2s, box-shadow .2s, background .2s;
    cursor: pointer;
}
div[role="radiogroup"] > label:hover { border-color: #4a4a58 !important; }
div[role="radiogroup"] > label:has(input:checked) {
    border-color: var(--violet) !important;
    background: rgba(139,92,246,0.08) !important;
    box-shadow: 0 0 18px -6px rgba(139,92,246,0.6);
}
div[role="radiogroup"] > label p {
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 1rem !important;
    color: var(--text) !important;
}
[data-testid="stRadio"] > label { display: none !important; } /* hide default widget label */

/* ---------- buttons ---------- */
.stButton > button {
    width: 100%;
    background: transparent !important;
    color: var(--text) !important;
    border: 1px solid var(--crimson) !important;
    border-radius: 10px !important;
    padding: .85rem 1rem !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: .95rem !important;
    letter-spacing: .12em;
    text-transform: lowercase;
    box-shadow: 0 0 22px -8px rgba(220,38,38,0.7), inset 0 0 12px -8px rgba(220,38,38,0.6);
    transition: all .25s ease;
    margin-top: .6rem;
}
.stButton > button:hover, .stButton > button:active, .stButton > button:focus {
    background: rgba(220,38,38,0.10) !important;
    border-color: #ef4444 !important;
    color: #fff !important;
    box-shadow: 0 0 32px -6px rgba(220,38,38,0.9), inset 0 0 14px -6px rgba(220,38,38,0.7);
}
.stButton > button p { color: inherit !important; font-family: inherit !important; }

/* small ghost "restart" button */
.ghost .stButton > button {
    border-color: var(--border) !important;
    box-shadow: none;
    color: var(--muted) !important;
    font-size: .75rem !important;
    padding: .5rem !important;
}
.ghost .stButton > button:hover { border-color: #4a4a58 !important; box-shadow: none; }

/* ---------- reveal ---------- */
.verified {
    display: flex; align-items: center; gap: .55rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: .8rem; letter-spacing: .14em; text-transform: uppercase;
    color: var(--violet);
}
.dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--crimson);
    box-shadow: 0 0 10px var(--crimson);
    animation: pulse 1.8s ease-in-out infinite;
}
.result-row {
    display: flex; justify-content: space-between; gap: 1rem;
    padding: .7rem 0; border-bottom: 1px dashed var(--border);
    font-size: .92rem;
}
.result-row:last-of-type { border-bottom: none; }
.result-row .k { font-family: 'JetBrains Mono', monospace; color: var(--muted); font-size: .78rem; padding-top: 2px; }
.result-row .v { text-align: right; font-weight: 600; }
.readout { color: var(--muted); font-style: italic; font-size: .88rem; margin-top: .3rem; }

.message {
    font-size: 1.05rem; line-height: 1.7; margin: .4rem 0 0;
}
.message b { color: #fff; }
.message .pick { color: var(--violet); font-weight: 600; }
.sig {
    font-family: 'JetBrains Mono', monospace; font-size: .78rem;
    color: var(--muted); margin-top: 1.2rem;
}

/* minimalist sparkles */
.sparkles { position: absolute; inset: 0; pointer-events: none; overflow: hidden; border-radius: 14px; }
.sparkles span {
    position: absolute; color: var(--text); opacity: 0;
    font-size: .7rem; animation: twinkle 3.2s ease-in-out infinite;
}
.sparkles span:nth-child(1) { top: 10%; right: 8%;  animation-delay: .2s; }
.sparkles span:nth-child(2) { top: 26%; right: 18%; animation-delay: 1.1s; font-size: .5rem; color: var(--violet); }
.sparkles span:nth-child(3) { top: 8%;  left: 46%;  animation-delay: 2.0s; font-size: .55rem; }
.sparkles span:nth-child(4) { bottom: 12%; left: 7%; animation-delay: 1.5s; color: var(--crimson); font-size: .5rem; }
.sparkles span:nth-child(5) { bottom: 20%; right: 6%; animation-delay: .7s; font-size: .6rem; }

.divider { height: 1px; background: var(--border); margin: 1.1rem 0; }

/* ---------- warnings ---------- */
[data-testid="stAlert"] {
    background: rgba(220,38,38,0.08) !important;
    border: 1px solid rgba(220,38,38,0.4) !important;
    border-radius: 10px !important;
}
[data-testid="stAlert"] * { color: var(--text) !important; font-family: 'JetBrains Mono', monospace !important; font-size: .82rem !important; }

/* ---------- animations ---------- */
@keyframes fadeUp { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes blink { 50% { opacity: 0; } }
@keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: .35; } }
@keyframes twinkle {
    0%, 100% { opacity: 0; transform: scale(.6) rotate(0deg); }
    50% { opacity: .9; transform: scale(1) rotate(45deg); }
}

@media (max-width: 380px) {
    .title { font-size: 1.5rem; }
    .card { padding: 1.3rem 1.1rem; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
#  state
# ─────────────────────────────────────────────────────────────
if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.creature = None
    st.session_state.hangout = None


def go(step: int) -> None:
    st.session_state.step = step


def restart() -> None:
    st.session_state.step = 1
    st.session_state.creature = None
    st.session_state.hangout = None
    for k in ("q1", "q2"):
        st.session_state.pop(k, None)


# ─────────────────────────────────────────────────────────────
#  screen 1 — the hook
# ─────────────────────────────────────────────────────────────
def screen_hook() -> None:
    st.markdown(
        """
        <div class="card accent">
            <div class="mono"><span class="hl">~/</span>vibe_check <span class="red">●</span> standby</div>
            <div class="title">// quick 10-second<br>vibe check<span class="cursor"></span></div>
            <p class="sub">two questions. no wrong answers.<br>results are classified until the end.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.button("initiate", on_click=go, args=(2,), use_container_width=True)


# ─────────────────────────────────────────────────────────────
#  screen 2 — questions
# ─────────────────────────────────────────────────────────────
def screen_questions() -> None:
    st.markdown(
        """
        <div class="mono"><span class="hl">~/</span>vibe_check <span class="red">●</span> scanning</div>
        <div class="q-label">[01/02]</div>
        <div class="q-text">Pick your supernatural alignment:</div>
        """,
        unsafe_allow_html=True,
    )
    creature = st.radio("alignment", CREATURES, index=None, key="q1", label_visibility="collapsed")

    st.markdown(
        """
        <div class="q-label">[02/02]</div>
        <div class="q-text">Ideal low-key hangout vibe:</div>
        """,
        unsafe_allow_html=True,
    )
    hangout = st.radio("hangout", HANGOUTS, index=None, key="q2", label_visibility="collapsed")

    if st.button("run diagnostic", use_container_width=True):
        if creature is None or hangout is None:
            st.warning("> error: both fields required to proceed")
        else:
            st.session_state.creature = creature
            st.session_state.hangout = hangout
            with st.spinner("analyzing aura..."):
                time.sleep(1.1)
            go(3)
            st.rerun()


# ─────────────────────────────────────────────────────────────
#  screen 3 — the reveal
# ─────────────────────────────────────────────────────────────
def screen_reveal() -> None:
    creature = st.session_state.creature
    hangout = st.session_state.hangout

    c = html.escape(creature)
    h = html.escape(hangout)
    readout = html.escape(CREATURE_READOUT[creature])
    hangout_phrase = html.escape(HANGOUT_PHRASE[hangout])
    creature_phrase = html.escape(creature.lower().replace(" / ", "/"))

    st.markdown(
        f"""
        <div class="card accent">
            <div class="sparkles"><span>✦</span><span>✦</span><span>✧</span><span>✦</span><span>✧</span></div>
            <div class="verified"><span class="dot"></span>Alignment Verified</div>
            <div class="divider"></div>
            <div class="result-row"><span class="k">ALIGNMENT</span><span class="v">{c}</span></div>
            <div class="readout">{readout}</div>
            <div class="divider"></div>
            <div class="result-row"><span class="k">PREFERRED_VIBE</span><span class="v">{h}</span></div>
            <div class="result-row"><span class="k">STATUS</span><span class="v" style="color:var(--violet)">compatible ✓</span></div>
        </div>

        <div class="card" style="animation-delay:.25s">
            <div class="mono" style="margin-bottom:.6rem"><span class="hl">//</span> transmission.txt</div>
            <p class="message">
                Honest reason I coded this: we barely talk, but I think you're
                <b>really cute</b> and I'd genuinely love to get to know you.
            </p>
            <p class="message" style="margin-top:.8rem">
                No pressure at all — if you're down for
                <span class="pick">{hangout_phrase}</span> sometime
                (even if you did pick <span class="pick">{creature_phrase}</span>),
                just reply to my message.
            </p>
            <div class="sig">— end of transmission <span class="cursor"></span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="ghost">', unsafe_allow_html=True)
    st.button("↺ run it again", on_click=restart, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
#  router
# ─────────────────────────────────────────────────────────────
SCREENS = {1: screen_hook, 2: screen_questions, 3: screen_reveal}
SCREENS[st.session_state.step]()
