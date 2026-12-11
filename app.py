import html

import streamlit as st

st.set_page_config(q
    page_title="big fish to fry",
    layout="centered",
    initial_sidebar_state="collapsed",
)

CREATURES = ["Vampire", "Werewolf", "Fallen Angel", "Ghost / Phantom"]
HANGOUTS = [
    "Late-night drive + good playlist",
    "Grabbing coffee",
    "Thrift run",
    "Gaming / arcade",
    "Just vibing & talking",
]

# how each answer reads inside the final message
HANGOUT_PHRASE = {
    "Late-night drive + good playlist": "a late-night drive with a good playlist",
    "Grabbing coffee": "grabbing coffee",
    "Thrift run": "a thrift run",
    "Gaming / arcade": "the arcade or some gaming",
    "Just vibing & talking": "just hanging out and talking",
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500&display=swap');

:root {
    --bg: #0e0e11;
    --card: #18181d;
    --line: #2e2e38;
    --text: #f0f0f5;
    --dim: #85858f;
    --accent: #8b5cf6;
}

#MainMenu, footer, header, [data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], .stDeployButton {
    display: none !important;
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text);
    font-family: 'IBM Plex Mono', ui-monospace, monospace;
}
.block-container { max-width: 440px !important; padding: 3.5rem 1.25rem 3rem !important; }
p, span, label, div { color: var(--text); }

.tag, .copy, .picks, .note { font-family: 'IBM Plex Mono', ui-monospace, monospace !important; }
.tag { font-size: .75rem; color: var(--dim); letter-spacing: .02em; }
.tag b { color: var(--accent); font-weight: 500; }

h1.big {
    font-family: 'Instrument Serif', Georgia, serif;
    font-weight: 400;
    font-size: 3.1rem;
    line-height: 1;
    margin: .9rem 0 1.1rem;
    padding: 0;
    color: var(--text);
}
h1.big i { color: var(--accent); }

.copy { font-size: .9rem; line-height: 1.65; color: var(--dim); margin: 0 0 2rem; }

.q {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: 1.6rem;
    line-height: 1.15;
    margin: 2rem 0 .7rem;
}
.q span { font-family: 'IBM Plex Mono', monospace; font-size: .75rem; color: var(--dim); display: block; margin-bottom: .35rem; }

/* radio options as a plain list, no circles */
[data-testid="stElementContainer"]:has([data-testid="stRadio"]), [data-testid="stRadio"] { width: 100% !important; }
div[role="radiogroup"] { gap: 0 !important; flex-direction: column !important; border-top: 1px solid var(--line); width: 100%; }
div[role="radiogroup"] > div { width: 100%; border-bottom: 1px solid var(--line); border-left: 2px solid transparent; }
div[role="radiogroup"] > div:has(input:checked) { border-left-color: var(--accent); background: var(--card); }
[data-testid="stRadioOption"] { width: 100%; margin: 0 !important; padding: .85rem .8rem !important; cursor: pointer; }
[data-testid="stRadioOption"] > div > div:first-child:not([data-testid]) { display: none !important; }
[data-testid="stRadioOption"] p { font-family: 'IBM Plex Mono', monospace !important; font-size: .9rem !important; margin: 0; }
div[role="radiogroup"] > div:has(input:checked) p { color: #fff !important; }

.stButton > button {
    width: 100%;
    margin-top: 1.8rem;
    padding: .8rem 1rem;
    background: var(--accent) !important;
    border: 1px solid var(--accent) !important;
    border-radius: 3px !important;
    color: #fff !important;
    box-shadow: none !important;
}
.stButton > button:hover, .stButton > button:focus, .stButton > button:active {
    background: #7c3aed !important;
    border-color: #7c3aed !important;
    color: #fff !important;
}
.stButton > button p { font-family: 'IBM Plex Mono', monospace !important; font-size: .9rem !important; color: #fff !important; }

.st-key-back .stButton > button {
    background: transparent !important;
    border-color: var(--line) !important;
    margin-top: 1rem;
}
.st-key-back .stButton > button p { color: var(--dim) !important; font-size: .8rem !important; }

.card {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 3px;
    padding: 1.4rem 1.3rem;
    margin-top: 1.4rem;
}
.picks { display: grid; grid-template-columns: auto 1fr; gap: .45rem 1.2rem; font-size: .85rem; }
.picks .k { color: var(--dim); }
.note { font-size: .95rem; line-height: 1.75; margin: 0; }
.note + .note { margin-top: 1rem; }
.note em { font-style: normal; color: var(--accent); }

[data-testid="stAlert"] { background: transparent !important; border: 1px solid var(--line) !important; border-radius: 3px !important; }
[data-testid="stAlert"] * { font-family: 'IBM Plex Mono', monospace !important; font-size: .8rem !important; color: var(--dim) !important; }

@media (max-width: 380px) { h1.big { font-size: 2.6rem; } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 1


def go(step):
    st.session_state.step = step


def restart():
    st.session_state.step = 1
    for k in ("q1", "q2", "creature", "hangout"):
        st.session_state.pop(k, None)


def intro():
    st.markdown(
        """
        <div class="tag">// <b>01</b> of 03</div>
        <h1 class="big">big fish<br><i>to fry.</i></h1>
        <p class="copy">two questions, no wrong answers.
        the point of it is at the end.</p>
        """,
        unsafe_allow_html=True,
    )
    st.button("initiate", on_click=go, args=(2,), use_container_width=True)


def questions():
    st.markdown('<div class="tag">// <b>02</b> of 03</div>', unsafe_allow_html=True)

    st.markdown('<div class="q"><span>q1</span>Pick your supernatural alignment:</div>', unsafe_allow_html=True)
    creature = st.radio("alignment", CREATURES, index=None, key="q1", label_visibility="collapsed")

    st.markdown('<div class="q"><span>q2</span>Ideal low-key hangout vibe:</div>', unsafe_allow_html=True)
    hangout = st.radio("hangout", HANGOUTS, index=None, key="q2", label_visibility="collapsed")

    if st.button("run diagnostic", use_container_width=True):
        if creature is None or hangout is None:
            st.warning("pick one for both first")
        else:
            st.session_state.creature = creature
            st.session_state.hangout = hangout
            go(3)
            st.rerun()


def reveal():
    creature = st.session_state.creature
    hangout = st.session_state.hangout
    activity = html.escape(HANGOUT_PHRASE[hangout])
    monster = html.escape(creature.lower().replace(" / ", "/"))

    st.markdown(
        f"""
        <div class="tag">// <b>03</b> of 03</div>
        <h1 class="big">alignment<br><i>verified.</i></h1>

        <div class="picks">
            <span class="k">alignment</span><span>{html.escape(creature)}</span>
            <span class="k">vibe</span><span>{html.escape(hangout)}</span>
        </div>

        <div class="card">
            <p class="note">Honest reason I coded this: we barely talk, but I think you're
            really cute and I'd genuinely love to get to know you.</p>
            <p class="note">No pressure at all. If you're down for <em>{activity}</em>
            sometime (even if you did pick <em>{monster}</em>), just reply to my message.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="back"):
        st.button("start over", on_click=restart, use_container_width=True)


{1: intro, 2: questions, 3: reveal}[st.session_state.step]()
