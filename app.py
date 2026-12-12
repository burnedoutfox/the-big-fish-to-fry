import base64
import html
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="are you a werewolf?",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# wolf points feed the certainty score
MOON = {
    "q": "The full moon rises. What do you say?",
    "options": {
        "awooo": 5,
        "awwwoooooooo": 9,
        "I just stare at it": 3,
        "hair starts growing and my fangs show": 13,
    },
}
OTHER = {
    "q": "If you wanna be something different, what do you choose?",
    "options": ["Vampire", "Siren", "Angel", "i would never give up my roots"],
}
# how each hangout reads inside the final message
HANGOUTS = {
    "Arcade": "the arcade",
    "Chilling and talking": "just chilling and talking",
    "Listening to music": "listening to some music together",
    "Getting coffee": "getting coffee",
}


IMG_DIR = Path(__file__).parent


def img_tag(name, cls):
    # inline the picture so it can be styled; skip quietly if the file isn't there
    path = IMG_DIR / name
    if not path.exists():
        return ""
    data = base64.b64encode(path.read_bytes()).decode()
    return f'<img class="{cls}" src="data:image/jpeg;base64,{data}" alt="">'


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500;700&display=swap');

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
.block-container { max-width: 440px !important; padding: 3rem 1.25rem 3rem !important; }
p, span, label, div { color: var(--text); }

.tag, .copy, .picks, .note, .fine { font-family: 'IBM Plex Mono', ui-monospace, monospace !important; }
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

.copy { font-size: .9rem; line-height: 1.65; color: var(--dim); margin: 0 0 1.6rem; }

.howl { display: block; width: 132px; height: 132px; object-fit: cover; border-radius: 3px; border: 1px solid var(--line); margin: 0 0 1.6rem; }
.meme { display: block; width: 100% !important; max-width: 260px !important; height: auto !important; object-fit: cover !important; border-radius: 3px; border: 1px solid var(--line); margin: 1.8rem auto 0; }
.meme-cap { text-align: center; font-size: .78rem; color: var(--dim); margin-top: .6rem; font-family: 'IBM Plex Mono', monospace !important; }

.q {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: 1.6rem;
    line-height: 1.15;
    margin: 2rem 0 .7rem;
}
.q span { font-family: 'IBM Plex Mono', monospace; font-size: .75rem; color: var(--dim); display: block; margin-bottom: .35rem; }

/* radio options as a plain list, no circles (works on old and new streamlit) */
[data-testid="stElementContainer"]:has([data-testid="stRadio"]), [data-testid="stRadio"], [data-testid="stRadio"] > div { width: 100% !important; }
div[role="radiogroup"] { gap: 0 !important; flex-direction: column !important; border-top: 1px solid var(--line); width: 100%; }
div[role="radiogroup"] > div, div[role="radiogroup"] > label[data-baseweb="radio"] {
    width: 100%;
    margin: 0 !important;
    border-bottom: 1px solid var(--line);
    border-left: 2px solid transparent;
}
div[role="radiogroup"] > div:has(input:checked), div[role="radiogroup"] > label[data-baseweb="radio"]:has(input:checked) {
    border-left-color: var(--accent);
    background: var(--card);
}
[data-testid="stRadioOption"], div[role="radiogroup"] > label[data-baseweb="radio"] {
    width: 100%; margin: 0 !important; padding: .85rem .8rem !important; cursor: pointer;
}
/* hide the circles */
[data-testid="stRadioOption"] > div > div:first-child:not([data-testid]),
div[role="radiogroup"] > label[data-baseweb="radio"] > div:first-child { display: none !important; }
div[role="radiogroup"] p { font-family: 'IBM Plex Mono', monospace !important; font-size: .9rem !important; margin: 0; }
div[role="radiogroup"] > div:has(input:checked) p, div[role="radiogroup"] > label:has(input:checked) p { color: #fff !important; }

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

/* result */
.score { display: flex; align-items: baseline; gap: .6rem; margin: -.2rem 0 .3rem; }
.score .n { font-family: 'Instrument Serif', Georgia, serif; font-size: 2.4rem; color: var(--accent); line-height: 1; }
.score .l { font-size: .8rem; color: var(--dim); }
.bar { height: 4px; background: var(--line); border-radius: 2px; margin-bottom: 1.4rem; overflow: hidden; }
.bar div { height: 100%; background: var(--accent); }

.picks { display: grid; grid-template-columns: auto 1fr; gap: .45rem 1.2rem; font-size: .82rem; }
.picks .k { color: var(--dim); }

/* the "no awoo" sign */
.sign {
    margin: 1.6rem auto 0;
    max-width: 290px;
    background: #f4f4f0;
    border: 3px solid #111;
    outline: 6px solid #f4f4f0;
    border-radius: 4px;
    padding: 1rem 1rem .9rem;
    text-align: center;
    transform: rotate(-1.5deg);
}
.sign * { color: #111 !important; font-family: Arial, Helvetica, sans-serif !important; }
.sign .no { font-size: 2.2rem; font-weight: 900; letter-spacing: .02em; line-height: 1; }
.sign .fine { font-size: 1.05rem; font-weight: 700; margin-top: .5rem; font-family: Arial, Helvetica, sans-serif !important; }
.sign-cap { font-family: 'IBM Plex Mono', monospace !important; text-align: center; font-size: .75rem; color: var(--dim); margin-top: .9rem; }

.card {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 3px;
    padding: 1.4rem 1.3rem;
    margin-top: 1.6rem;
}
.note { font-size: .95rem; line-height: 1.75; margin: 0; }
.note + .note { margin-top: 1rem; }
.note em { font-style: normal; color: var(--accent); }

[data-testid="stAlert"] { background: transparent !important; border: 1px solid var(--line) !important; border-radius: 3px !important; }
[data-testid="stAlert"] * { font-family: 'IBM Plex Mono', monospace !important; font-size: .8rem !important; color: var(--dim) !important; }

@media (max-width: 380px) { h1.big { font-size: 2.6rem; } }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

TOTAL = 3

if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.answers = {}


def go(step):
    st.session_state.step = step


def restart():
    st.session_state.clear()
    st.session_state.step = 1
    st.session_state.answers = {}


def tag(n):
    st.markdown(f'<div class="tag">// <b>0{n}</b> of 0{TOTAL}</div>', unsafe_allow_html=True)


def ask(label, question, options, key):
    st.markdown(f'<div class="q"><span>{label}</span>{html.escape(question)}</div>', unsafe_allow_html=True)
    return st.radio(question, list(options), index=None, key=key, label_visibility="collapsed")


def intro():
    st.markdown(
        f"""
        {img_tag("howl.jpg", "howl")}
        <div class="tag">// <b>01</b> of 03</div>
        <h1 class="big">are you a<br><i>werewolf?</i></h1>
        <p class="copy">a real test made by vampire experts.<br>
        three questions. answer honestly. the moon is watching.</p>
        """,
        unsafe_allow_html=True,
    )
    st.button("begin test", on_click=go, args=(2,), use_container_width=True)


def questions():
    tag(2)
    moon = ask("q1", MOON["q"], MOON["options"], "q1")
    other = ask("q2", OTHER["q"], OTHER["options"], "q2")
    hang = ask("q3", "Ideal low-key hangout (in human form):", HANGOUTS, "q3")
    if st.button("get results", use_container_width=True):
        if None in (moon, other, hang):
            st.warning("answer all three. the moon insists.")
        else:
            st.session_state.answers.update(moon=moon, other=other, hangout=hang)
            go(3)
            st.rerun()


def certainty():
    # nobody scores below 87%. that's just science.
    return min(100, 87 + MOON["options"][st.session_state.answers["moon"]])


def result():
    tag(3)
    a = st.session_state.answers
    pct = certainty()
    activity = html.escape(HANGOUTS[a["hangout"]])
    if a["other"] in ("Vampire", "Siren", "Angel"):
        label = "in denial"
        other = f'would rather be {"an" if a["other"][0] in "AEIOU" else "a"} {a["other"].lower()}'
    else:
        label = "loyalty"
        other = "would never give up their roots"

    st.markdown(
        f"""
        <h1 class="big">results:<br><i>werewolf.</i></h1>
        <div class="score"><span class="n">{pct}%</span><span class="l">certainty</span></div>
        <div class="bar"><div style="width:{pct}%"></div></div>

        <div class="picks">
            <span class="k">howl</span><span>{html.escape(a["moon"])}</span>
            <span class="k">{label}</span><span>{other}</span>
            <span class="k">hangout</span><span>{html.escape(a["hangout"].lower())}</span>
        </div>

        <div class="sign">
            <div class="no">NO AWOO</div>
            <div class="fine">$350 FINE</div>
        </div>
        <div class="sign-cap">please keep this in mind going forward.</div>

        <div class="card">
            <p class="note"> hi shahd tbh the reason I made this: werewolves were the first thing
            we ever talked about. We barely talk, and I think you're really cute and i enjoyed talking to u so, I'd
            genuinely love to get to know you.</p>
            <p class="note"> If you're down for <em>{activity}</em>
            sometime, just tell me and if not also tell me :> (Replying &ldquo;awoo&rdquo; counts. I&rsquo;ll pay the fine btw.)</p>
        </div>

        {img_tag("sad_wolf.jpg", "meme")}
        <div class="meme-cap">me after sending this, waiting for your reply</div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="back"):
        st.button("take it again", on_click=restart, use_container_width=True)


{1: intro, 2: questions, 3: result}[st.session_state.step]()
