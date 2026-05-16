import streamlit as st
import io
import wave
import math
import numpy as np
import urllib.parse

# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
MODES = {
    "Chewed Out by Boss": {
        "desc":    "RAGE RESET  ·  BOSS TRAUMA DETOX  ·  5s INHALE / 5s EXHALE",
        "freq_l":  200.0, "beat": 6.0,  "solf": 432, "cycle": 10,
        "target":  "6 Hz Theta",  "solf_lbl": "432 Hz",
        "affirm":  "MY WORTH IS ABSOLUTE",
        "sci": ("Unfair criticism triggers cortisol spikes that lock the amygdala in fight-or-flight. "
                "6 Hz Theta entrainment short-circuits the threat response while 432 Hz dissolves "
                "residual adrenaline — restoring executive-function clarity within minutes."),
        "accent": "#f97316", "glow": "rgba(249,115,22,",
    },
    "Heartbreak & Betrayal": {
        "desc":    "MIRACLE FREQUENCY  ·  HEART REPAIR  ·  6s INHALE / 6s EXHALE",
        "freq_l":  200.0, "beat": 5.0,  "solf": 528, "cycle": 12,
        "target":  "5 Hz Theta",  "solf_lbl": "528 Hz",
        "affirm":  "I AM WHOLE AND HEALED",
        "sci": ("Betrayal fractures the brain's social-bonding circuits. "
                "5 Hz Theta guides the mind to the boundary between waking and sleep — "
                "the state where emotional wounds are most malleable. "
                "528 Hz accelerates cellular repair and reboots compassion pathways."),
        "accent": "#a855f7", "glow": "rgba(168,85,247,",
    },
    "Relationship Detox": {
        "desc":    "HARMONY WAVE  ·  CONFLICT DISSOLUTION  ·  5s INHALE / 5s EXHALE",
        "freq_l":  200.0, "beat": 7.0,  "solf": 639, "cycle": 10,
        "target":  "7 Hz Theta",  "solf_lbl": "639 Hz",
        "affirm":  "PEACE FLOWS THROUGH ME",
        "sci": ("Conflict charges the nervous system with sustained low-grade threat signals. "
                "7 Hz Theta bridges conscious reasoning and subconscious reaction. "
                "639 Hz — the interpersonal harmony frequency — rebalances the electromagnetic field "
                "shared between people in close relationship."),
        "accent": "#10b981", "glow": "rgba(16,185,129,",
    },
    "Brain Reset (Digital Detox)": {
        "desc":    "DEEP DELTA REST  ·  SCREEN FATIGUE FLUSH  ·  6s INHALE / 6s EXHALE",
        "freq_l":  200.0, "beat": 4.0,  "solf": 174, "cycle": 12,
        "target":  "4 Hz Delta",  "solf_lbl": "174 Hz",
        "affirm":  "MY MIND IS CLEAR AND FREE",
        "sci": ("Screens suppress melatonin and keep cortical arousal abnormally high. "
                "4 Hz Delta replicates the brain's own deep-sleep signature, flushing metabolic waste. "
                "174 Hz acts as a natural analgesic, relieving tension behind the eyes and neck."),
        "accent": "#3b82f6", "glow": "rgba(59,130,246,",
    },
    "Subconscious Awakening": {
        "desc":    "COSMIC ALPHA  ·  GENIUS AWAKENING  ·  4s INHALE / 4s EXHALE",
        "freq_l":  200.0, "beat": 10.0, "solf": 963, "cycle": 8,
        "target":  "10 Hz Alpha", "solf_lbl": "963 Hz",
        "affirm":  "MY POTENTIAL IS UNSTOPPABLE",
        "sci": ("10 Hz Alpha is the gateway to flow state — the frequency at which the "
                "default-mode network quiets and latent creativity surges. "
                "963 Hz resonates with the pineal gland, associated with heightened intuition "
                "and access to deeper intelligence."),
        "accent": "#f59e0b", "glow": "rgba(245,158,11,",
    },
    "Deep Cellular Healing": {
        "desc":    "CELL-REPAIR DELTA  ·  WHOLE-BODY RESET  ·  6s INHALE / 6s EXHALE",
        "freq_l":  200.0, "beat": 4.5,  "solf": 528, "cycle": 12,
        "target":  "4.5 Hz Delta", "solf_lbl": "528 Hz",
        "affirm":  "EVERY CELL HEALS NOW",
        "sci": ("4.5 Hz sits at the deepest theta/delta boundary where growth hormone peaks. "
                "528 Hz enhances ATP synthesis and reduces oxidative stress — together they "
                "create the optimal environment for whole-body cellular regeneration."),
        "accent": "#22c55e", "glow": "rgba(34,197,94,",
    },
    "Wealth & Abundance Magnet": {
        "desc":    "PROSPERITY ALPHA  ·  ABUNDANCE ATTRACTION  ·  5s INHALE / 5s EXHALE",
        "freq_l":  200.0, "beat": 8.0,  "solf": 741, "cycle": 10,
        "target":  "8 Hz Alpha",  "solf_lbl": "741 Hz",
        "affirm":  "I AM A MONEY MAGNET",
        "sci": ("Scarcity thinking is locked in chronic sympathetic activation. "
                "8 Hz Alpha dissolves financial fear and opens the prefrontal cortex to opportunity. "
                "741 Hz clears subconscious blocks around self-worth and amplifies manifestation clarity."),
        "accent": "#eab308", "glow": "rgba(234,179,8,",
    },
    "Midnight Anxiety Relief": {
        "desc":    "ULTRA-DELTA  ·  FEAR & ANXIETY ERASURE  ·  7s INHALE / 7s EXHALE",
        "freq_l":  200.0, "beat": 3.5,  "solf": 396, "cycle": 14,
        "target":  "3.5 Hz Delta", "solf_lbl": "396 Hz",
        "affirm":  "I AM SAFE AND AT PEACE",
        "sci": ("Late-night anxiety loops because the brain cannot reach restorative delta. "
                "3.5 Hz — the deepest programmable delta frequency — forces that transition. "
                "396 Hz dismantles root-level fear, releasing guilt and grief that feed the 3 a.m. dread cycle."),
        "accent": "#818cf8", "glow": "rgba(129,140,248,",
    },
    "Ultimate Morning Charge": {
        "desc":    "BETA SURGE  ·  PEAK ENERGY CHARGE  ·  4s INHALE / 4s EXHALE",
        "freq_l":  200.0, "beat": 14.0, "solf": 852, "cycle": 8,
        "target":  "14 Hz Beta",  "solf_lbl": "852 Hz",
        "affirm":  "I AM UNSTOPPABLE TODAY",
        "sci": ("14 Hz Beta activates the reticular activating system, priming the brain "
                "to filter for opportunity and momentum. "
                "852 Hz sharpens intuition, giving the decisive edge to dominate the coming day."),
        "accent": "#fb923c", "glow": "rgba(251,146,60,",
    },
    "Absolute Self-Acceptance": {
        "desc":    "PURE THETA  ·  TOTAL SELF-FORGIVENESS  ·  5s INHALE / 5s EXHALE",
        "freq_l":  200.0, "beat": 7.5,  "solf": 432, "cycle": 10,
        "target":  "7.5 Hz Theta", "solf_lbl": "432 Hz",
        "affirm":  "I AM ENOUGH AS I AM",
        "sci": ("Chronic self-criticism suppresses the brain's self-compassion center. "
                "7.5 Hz Theta softens the inner critic by bridging conscious thought and "
                "the subconscious narrative where self-worth is stored. "
                "432 Hz envelops the nervous system in unconditional acceptance."),
        "accent": "#f43f5e", "glow": "rgba(244,63,94,",
    },
}

DURATION_MAP = {
    "3 min  —  Free Trial":  180,
    "5 min  —  Free Trial":  300,
    "10 min  —  Premium":    600,
}

SHARE_TEXT = (
    "Just force-reset my brainwaves with NEURO-AWAKENER v2.0. "
    "Total game-changer for burnout recovery. Try it: "
    "https://neuro-awakener.streamlit.app"
)
SHARE_URL = "https://twitter.com/intent/tweet?text=" + urllib.parse.quote(SHARE_TEXT)

SAMPLE_RATE   = 44100
FADE_SEC      = 4
AMP_BINAURAL  = 0.50
AMP_SOLFEGGIO = 0.35

# ---------------------------------------------------------------------------
st.set_page_config(page_title="NEURO-AWAKENER v2.0", page_icon=":brain:", layout="centered")

# Anti-translate meta
st.markdown("""
<meta name="google" content="notranslate">
<meta name="google-translate-customization" content="notranslate">
<meta http-equiv="Content-Language" content="en">
""", unsafe_allow_html=True)

# Anti-translate JS
st.markdown("""
<script>
(function(){
  var R=document.documentElement;
  function lock(el){if(el.nodeType!==1)return;el.setAttribute('translate','no');el.classList.add('notranslate');}
  function lockAll(){R.setAttribute('lang','en');lock(R);document.querySelectorAll('*').forEach(lock);}
  lockAll();
  [600,1500,3000].forEach(function(ms){setTimeout(lockAll,ms);});
  new MutationObserver(function(muts){muts.forEach(function(m){m.addedNodes.forEach(function(n){lock(n);if(n.querySelectorAll)n.querySelectorAll('*').forEach(lock);});});}).observe(R,{childList:true,subtree:true});
})();
</script>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Global CSS
# ---------------------------------------------------------------------------
st.markdown("""
<style>
/* ── Reset Streamlit chrome ── */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container {
    max-width: 740px !important;
    padding: 0.6rem 1.4rem 1.2rem 1.4rem !important;
}
* { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
               'Helvetica Neue', Arial, sans-serif; box-sizing: border-box; }

/* ── App background ── */
.stApp {
    background: radial-gradient(ellipse at 50% 0%, #0d1e35 0%, #060a12 65%);
    color: #b8c9e0;
}

/* ── Title block ── */
.na-title {
    font-size: 2.1rem; font-weight: 900; text-align: center;
    letter-spacing: 0.12em;
    background: linear-gradient(100deg, #22d3ee 0%, #818cf8 48%, #a78bfa 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 0.1rem; padding-top: 0.2rem;
}
.na-sub {
    text-align: center; color: #334155; font-size: 0.72rem;
    letter-spacing: 0.20em; text-transform: uppercase; margin-bottom: 0.7rem;
}
.na-hint {
    text-align: center; color: #475569; font-size: 0.80rem;
    margin-bottom: 0.9rem; line-height: 1.6;
}
.na-hint em { font-style: normal; font-weight: 700; color: #818cf8; }

/* ── Selectors ── */
[data-testid="stSelectbox"] > label,
[data-testid="stRadio"]     > label {
    color: #4b6280 !important; font-size: 0.70rem !important;
    letter-spacing: 0.12em !important; text-transform: uppercase !important;
    margin-bottom: 0.2rem !important;
}
[data-testid="stRadio"] div[role="radiogroup"] label { color: #7a9ab8 !important; font-size: 0.82rem !important; }

/* ── Premium badge ── */
.premium-badge {
    background: linear-gradient(90deg,#92400e18,#eab30828,#92400e18);
    border: 1px solid #eab30850; border-radius: 6px;
    padding: 0.35rem 0.8rem; color: #eab308;
    font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em;
    text-align: center; margin-top: 0.4rem; margin-bottom: 0.5rem;
}

/* ── Breathing circle (MAIN CENTERPIECE) ── */
.breath-wrap {
    display: flex; flex-direction: column;
    align-items: center; gap: 0.9rem;
    margin: 1.0rem 0 0.8rem 0;
}
.breath-ring-container {
    position: relative; width: 190px; height: 190px;
    display: flex; align-items: center; justify-content: center;
}
.breath-ring {
    position: absolute; width: 190px; height: 190px; border-radius: 50%;
}
.affirm-text {
    position: absolute; z-index: 10;
    width: 76%; text-align: center;
    font-size: 0.50rem; font-weight: 900; letter-spacing: 0.20em; line-height: 1.55;
    color: rgba(255,255,255,0.95);
    text-shadow: 0 0 16px rgba(255,255,255,0.55);
    animation: affirm-flash var(--cycle) ease-in-out infinite;
    pointer-events: none;
}
@keyframes affirm-flash {
    0%,36% { opacity:0; transform:scale(0.91); }
    50%     { opacity:1; transform:scale(1.00); }
    64%,100%{ opacity:0; transform:scale(0.91); }
}
.breath-label {
    font-size: 0.75rem; font-weight: 700; letter-spacing: 0.28em;
    height: 1.2rem; position: relative; width: 160px; text-align: center;
}
.breath-label .inhale { position: absolute; left:0; right:0; animation: show-inhale var(--cycle) ease-in-out infinite; }
.breath-label .exhale { position: absolute; left:0; right:0; animation: show-exhale var(--cycle) ease-in-out infinite; }
@keyframes show-inhale { 0%,2%{opacity:1} 48%,52%{opacity:0} 98%,100%{opacity:1} }
@keyframes show-exhale { 0%,2%{opacity:0} 48%,52%{opacity:1} 98%,100%{opacity:0} }
@keyframes breathe { 0%{transform:scale(0.80)} 50%{transform:scale(1.28)} 100%{transform:scale(0.80)} }

/* ── Mode status badge ── */
.mode-desc {
    text-align: center; font-size: 0.68rem; letter-spacing: 0.10em;
    text-transform: uppercase; padding: 0.35rem 1rem;
    border-radius: 999px; display: inline-block; width: 100%;
    margin-bottom: 0.9rem;
}

/* ── Stat cards ── */
.stat-grid {
    display: grid; grid-template-columns: repeat(4,1fr);
    gap: 0.55rem; margin-bottom: 0.9rem;
}
.stat-card {
    background: #0a101e; border: 1px solid #1a2540;
    border-radius: 12px; padding: 0.65rem 0.4rem; text-align: center;
}
.s-label { color: #3d5068; font-size: 0.62rem; letter-spacing: 0.07em; margin-bottom: 0.25rem; }
.s-value { color: #dde6f0; font-size: 1.10rem; font-weight: 700; margin-bottom: 0.2rem; }
.s-badge { font-size: 0.62rem; letter-spacing: 0.04em; }

/* ── Activate button (no emoji — pure CSS styling) ── */
[data-testid="stButton"] > button {
    background: linear-gradient(108deg, #0ea5e9 0%, #6366f1 52%, #a78bfa 100%) !important;
    color: #ffffff !important;
    font-size: 1.05rem !important; font-weight: 800 !important;
    letter-spacing: 0.15em !important; text-transform: uppercase !important;
    padding: 0.82rem 2rem !important; border: none !important;
    border-radius: 60px !important; width: 100% !important;
    box-shadow: 0 0 36px rgba(99,102,241,.40) !important;
    transition: opacity .2s, transform .15s !important;
    cursor: pointer !important;
}
[data-testid="stButton"] > button:hover  { opacity: .82 !important; transform: translateY(-2px) !important; }
[data-testid="stButton"] > button:active { transform: translateY(0) !important; }

/* ── Ready banner ── */
.ready-box {
    background: #061410; border: 1px solid #14532d; border-radius: 8px;
    padding: 0.6rem 1rem; color: #4ade80; font-size: 0.88rem; margin-bottom: 0.6rem;
}

/* ── Science card ── */
.sci-card {
    background: #09111f; border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.1rem; margin-top: 0.8rem;
    color: #566a82; font-size: 0.86rem; line-height: 1.75;
}
.sci-card .hi { color: #dde6f0; }
.sci-card .vi { color: #a78bfa; }
.sci-card .gr { color: #4ade80; }

/* ── Share section ── */
.share-section { text-align: center; margin-top: 1.2rem; margin-bottom: 0.5rem; }
.share-label { color: #2e4058; font-size: 0.68rem; letter-spacing: 0.18em;
               text-transform: uppercase; margin-bottom: 0.65rem; }
.share-btn {
    display: inline-flex; align-items: center; gap: 0.45rem;
    background: #0c1524; border: 1px solid #243048;
    color: #c8d8e8 !important; font-size: 0.88rem; font-weight: 700;
    letter-spacing: 0.12em; padding: 0.65rem 1.8rem;
    border-radius: 60px; text-decoration: none;
    transition: border-color .2s, box-shadow .2s, transform .15s;
}
.share-btn:hover {
    border-color: #6366f1; box-shadow: 0 0 20px rgba(99,102,241,.30);
    transform: translateY(-2px); color: #fff !important; text-decoration: none;
}
.share-btn svg { flex-shrink: 0; }

/* ── Footer ── */
.na-footer {
    text-align: center; color: #1a2535; font-size: 0.65rem;
    margin-top: 1.2rem; letter-spacing: 0.05em;
}
hr { border-color: #111e30 !important; margin: 0.7rem 0 !important; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Audio generation — numpy-accelerated
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def _build_audio(freq_l: float, beat: float, freq_solf: int, duration_sec: int) -> bytes:
    freq_r = freq_l + beat
    total  = SAMPLE_RATE * duration_sec
    fade   = SAMPLE_RATE * FADE_SEC
    t = np.arange(total, dtype=np.float32)
    env = np.ones(total, dtype=np.float32)
    env[:fade]  = np.linspace(0.0, 1.0, fade, dtype=np.float32)
    env[-fade:] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    tp = 2.0 * math.pi
    sf    = AMP_SOLFEGGIO * np.sin(tp * freq_solf * t / SAMPLE_RATE)
    left  = ((AMP_BINAURAL * np.sin(tp * freq_l  * t / SAMPLE_RATE) + sf) * env * 32767).astype(np.int16)
    right = ((AMP_BINAURAL * np.sin(tp * freq_r  * t / SAMPLE_RATE) + sf) * env * 32767).astype(np.int16)
    stereo = np.empty(total * 2, dtype=np.int16)
    stereo[0::2] = left
    stereo[1::2] = right
    buf = io.BytesIO()
    with wave.open(buf, "w") as wf:
        wf.setnchannels(2); wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE); wf.writeframes(stereo.tobytes())
    return buf.getvalue()


# ===========================================================================
# ①  TITLE & TAGLINE
# ===========================================================================
st.markdown('<div class="na-title" translate="no">NEURO-AWAKENER v2.0</div>', unsafe_allow_html=True)
st.markdown('<div class="na-sub"   translate="no">Force-recover your brain · Awaken your subconscious</div>', unsafe_allow_html=True)
st.markdown("""
<div class="na-hint" translate="no">
  Lock your gaze on the breathing sphere.&nbsp;
  <em>Inhale</em> as it expands — <em>Exhale</em> as it contracts.
</div>""", unsafe_allow_html=True)

# ===========================================================================
# ②  SELECTORS  (side-by-side columns)
# ===========================================================================
col_intent, col_dur = st.columns([5, 3])

with col_intent:
    mode_key = st.selectbox(
        "SELECT YOUR CURRENT SITUATION:",
        options=list(MODES.keys()),
        index=0,
        label_visibility="visible",
    )

with col_dur:
    dur_label = st.radio(
        "SESSION DURATION:",
        options=list(DURATION_MAP.keys()),
        index=0,
        label_visibility="visible",
    )

# Resolve data for selected mode
m            = MODES[mode_key]
duration_sec = DURATION_MAP[dur_label]
half         = m["cycle"] // 2
beat_disp    = f"{m['beat']:g}"
freq_r_disp  = f"{m['freq_l'] + m['beat']:g}"
dur_min      = duration_sec // 60

# ===========================================================================
# ③  PREMIUM BADGE  (conditional)
# ===========================================================================
if "Premium" in dur_label:
    st.markdown(
        '<div class="premium-badge" translate="no">'
        '&#9733; PREMIUM SESSION UNLOCKED — Extended entrainment for maximum neural depth.'
        '</div>',
        unsafe_allow_html=True,
    )

# ===========================================================================
# ⑤-dynamic  CSS per mode (must render BEFORE the breathing circle HTML)
# ===========================================================================
st.markdown(f"""
<style>
:root {{ --cycle: {m["cycle"]}s; }}
.breath-ring {{
    background: radial-gradient(circle at 38% 32%,
        {m["glow"]}0.90) 0%,
        rgba(80,60,200,0.40) 52%,
        rgba(4,8,16,0.00) 100%);
    animation: breathe {m["cycle"]}s cubic-bezier(0.45,0.05,0.55,0.95) infinite;
    box-shadow: 0 0 28px 6px {m["glow"]}0.20),
                0 0 55px 18px {m["glow"]}0.09),
                inset 0 0 18px 4px {m["glow"]}0.07);
}}
.affirm-text         {{ color: {m["accent"]}; text-shadow: 0 0 16px {m["glow"]}0.45); }}
.breath-label .inhale {{ color: {m["accent"]}; }}
.breath-label .exhale {{ color: {m["accent"]}aa; }}
.mode-desc            {{ background:{m["accent"]}14; color:{m["accent"]}; border:1px solid {m["accent"]}44; }}
.s-badge              {{ color: {m["accent"]}; }}
.sci-card             {{ border-left: 3px solid {m["accent"]}; }}
</style>
""", unsafe_allow_html=True)

# ===========================================================================
# ④  BREATHING SPHERE  (main centerpiece)
# ===========================================================================
st.markdown(f"""
<div class="breath-wrap" translate="no">
  <div class="breath-ring-container">
    <div class="breath-ring"></div>
    <div class="affirm-text">{m["affirm"]}</div>
  </div>
  <div class="breath-label">
    <span class="inhale">{half}s INHALE</span>
    <span class="exhale">{half}s EXHALE</span>
  </div>
</div>""", unsafe_allow_html=True)

# ===========================================================================
# ⑤  MODE STATUS BADGE
# ===========================================================================
st.markdown(
    f'<div class="mode-desc" translate="no">{m["desc"]}</div>',
    unsafe_allow_html=True,
)

# ===========================================================================
# ⑥  PARAMETER CARDS
# ===========================================================================
st.markdown(f"""
<div class="stat-grid" translate="no">
  <div class="stat-card">
    <div class="s-label">Left Ear</div>
    <div class="s-value">{int(m["freq_l"])} Hz</div>
    <div class="s-badge">Carrier</div>
  </div>
  <div class="stat-card">
    <div class="s-label">Right Ear</div>
    <div class="s-value">{freq_r_disp} Hz</div>
    <div class="s-badge">Carrier</div>
  </div>
  <div class="stat-card">
    <div class="s-label">Brain Target</div>
    <div class="s-value">{beat_disp} Hz</div>
    <div class="s-badge">{m["target"]}</div>
  </div>
  <div class="stat-card">
    <div class="s-label">Solfeggio</div>
    <div class="s-value">{m["solf_lbl"]}</div>
    <div class="s-badge">Stereo</div>
  </div>
</div>""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ===========================================================================
# ⑦  ACTIVATE BUTTON  (plain ASCII — no emoji — prevents A1 garbling)
# ===========================================================================
if st.button("ACTIVATE YOUR SHIELD", use_container_width=True):

    # ⑧  AUDIO PLAYER
    with st.spinner(f"Synthesizing {dur_min}-min session · {m['solf_lbl']} + {beat_disp} Hz binaural..."):
        audio_bytes = _build_audio(m["freq_l"], m["beat"], m["solf"], duration_sec)

    st.markdown(
        '<div class="ready-box" translate="no">'
        '&#10003; Session Ready — Put on stereo headphones and press play.'
        '</div>',
        unsafe_allow_html=True,
    )
    st.audio(audio_bytes, format="audio/wav")

    # ⑨  SCIENCE CARD
    st.markdown(f"""
<div class="sci-card" translate="no">
  <strong style="color:#22d3ee;">Science Behind This Session — {mode_key}</strong><br><br>
  <strong style="color:{m['accent']};">Binaural Beat — {m['target']}:</strong><br>
  <span class="hi">Left ear {int(m['freq_l'])}&thinsp;Hz</span> &nbsp;|&nbsp;
  <span class="hi">Right ear {freq_r_disp}&thinsp;Hz</span> &nbsp;&rarr;&nbsp;
  <span class="vi">{beat_disp}&thinsp;Hz cortical entrainment into {m['target']}</span>.<br><br>
  <strong style="color:#4ade80;">Solfeggio — {m['solf_lbl']}:</strong>&nbsp;
  <span class="gr">Pure {m['solf_lbl']} sine</span> layered into both channels for compounded neural reset.<br><br>
  <strong style="color:#818cf8;">Subliminal Affirmation — Active:</strong>&nbsp;
  <span class="hi">"{m['affirm']}"</span> flashes at peak inhale, imprinting directly on the subconscious.<br><br>
  <span style="color:#4a6080;">{m['sci']}</span>
</div>""", unsafe_allow_html=True)

# ===========================================================================
# ⑨  SHARE BUTTON  (always visible)
# ===========================================================================
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(f"""
<div class="share-section" translate="no">
  <div class="share-label">Spread the shield — help others recover</div>
  <a class="share-btn" href="{SHARE_URL}" target="_blank" rel="noopener noreferrer">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
      <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
    </svg>
    SHARE YOUR SHIELD ON X
  </a>
</div>
<div class="na-footer" translate="no">
  Stereo headphones required &nbsp;|&nbsp; Not a substitute for medical treatment
  &nbsp;|&nbsp; Do not use while driving
</div>""", unsafe_allow_html=True)
