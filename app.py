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
    "Zen Monastery Meditation": {
        "desc":    "ZEN MINDFULNESS  ·  TEMPLE BELL RESONANCE  ·  5s INHALE / 5s EXHALE",
        "freq_l":  150.0, "beat": 7.28,  "solf": 432, "cycle": 10,
        "target":  "7.28 Hz Theta (Zen)",  "solf_lbl": "432 Hz + Zen Bell",
        "affirm":  "MY MIND IS CLEAR AS EMPTY SPACE",
        "sci": ("Inspired by traditional Japanese Soto Zen temples. The 7.28 Hz Theta wave mimics "
                "the deep meditative state of Zen masters, while the custom-synthesized 'Orin' (temple bell) "
                "harmonic resonance purifies mental clutter and anchors presence in the eternal now."),
        "accent": "#d4af37", "glow": "rgba(212,175,55,", # 🎌 伝統的なゴールド
    },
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
}

DURATION_MAP = {
    "1 min  —  Matcha Time (脳の強制再起動)":  60,
    "3 min  —  Standard Detox (標準デトックス)":  180,
    "10 min  —  お賽銭 (Osaisen)":  600,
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
# Global CSS (🎌 漆黒と純和風金箔のプレミアム・ミニマリズム)
# ---------------------------------------------------------------------------
st.markdown("""
<style>
/* Reset Streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container {
    max-width: 740px !important;
    padding: 0.6rem 1.4rem 1.2rem 1.4rem !important;
}
* { font-sizing: border-box; }

@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;700&display=swap');

/* App background (日本の漆「うるし」をイメージした漆黒) */
.stApp {
    background: #0a0a0a;
    color: #d4d4d8;
}

/* 🎌 トップに配置する「禅の円相 (Enso Ring)」のサイバーグラフィック */
.enso-container {
    display: flex; justify-content: center; margin: 1rem 0 0.5rem 0;
}
.enso-ring {
    width: 70px; height: 70px;
    border: 2px solid #222;
    border-top: 2px solid #d4af37; /* 鈍い金箔 */
    border-radius: 50%;
    opacity: 0.8;
}

/* タイトルブロック */
.na-title {
    font-size: 2.2rem; font-weight: 700; text-align: center;
    letter-spacing: 0.18em; color: #ffffff;
    margin-bottom: 0.1rem; padding-top: 0.2rem;
    font-family: 'Noto Serif JP', serif !important;
}
.na-sub {
    text-align: center; color: #52525b; font-size: 0.72rem;
    letter-spacing: 0.22em; text-transform: uppercase; margin-bottom: 0.7rem;
    font-family: 'Noto Serif JP', serif !important;
}
.na-hint {
    text-align: center; color: #52525b; font-size: 0.80rem;
    margin-bottom: 0.9rem; line-height: 1.6;
}
.na-hint em { font-style: normal; font-weight: 700; color: #d4af37; font-family: 'Noto Serif JP', serif !important; }

/* Selectors */
[data-testid="stSelectbox"] > label,
[data-testid="stRadio"] > label {
    color: #52525b !important; font-size: 0.70rem !important;
    letter-spacing: 0.12em !important; text-transform: uppercase !important;
    margin-bottom: 0.2rem !important;
}
[data-testid="stRadio"] div[role="radiogroup"] label { color: #a1a1aa !important; font-size: 0.82rem !important; }

/* お賽銭 (Osaisen) バッジ */
.osaisen-badge {
    background: rgba(212,175,55, 0.04);
    border: 1px solid rgba(212,175,55, 0.2); border-radius: 4px;
    padding: 0.35rem 0.8rem; color: #d4af37;
    font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em;
    text-align: center; margin-top: 0.4rem; margin-bottom: 0.5rem;
    font-family: 'Noto Serif JP', serif !important;
}

/* Breathing circle */
.breath-wrap {
    display: flex; flex-direction: column;
    align-items: center; gap: 0.9rem;
    margin: 1.2rem 0 0.8rem 0;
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
    font-size: 0.52rem; font-weight: 700; letter-spacing: 0.20em; line-height: 1.55;
    color: rgba(255,255,255,0.95);
    text-shadow: 0 0 16px rgba(255,255,255,0.3);
    animation: affirm-flash var(--cycle) ease-in-out infinite;
    pointer-events: none;
    font-family: 'Noto Serif JP', serif !important;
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
@keyframes breathe { 0%{transform:scale(0.80)} 50%{transform:scale(1.25)} 100%{transform:scale(0.80)} }

/* Mode status badge */
.mode-desc {
    text-align: center; font-size: 0.68rem; letter-spacing: 0.10em;
    text-transform: uppercase; padding: 0.35rem 1rem;
    border-radius: 2px; display: inline-block; width: 100%;
    margin-bottom: 0.9rem;
}

/* Stat cards */
.stat-grid {
    display: grid; grid-template-columns: repeat(4,1fr);
    gap: 0.55rem; margin-bottom: 0.9rem;
}
.stat-card {
    background: #000000; border: 1px solid #1c1c1e;
    border-radius: 2px; padding: 0.65rem 0.4rem; text-align: center;
}
.st-label { color: #444444; font-size: 0.62rem; letter-spacing: 0.07em; margin-bottom: 0.25rem; }
.st-value { color: #e5e5e5; font-size: 1.10rem; font-weight: 700; margin-bottom: 0.2rem; }
.st-badge { font-size: 0.62rem; letter-spacing: 0.04em; }

/* 🎌 Activate button (白と黒、金箔のみの極限のミニマリズムボタン) */
[data-testid="stButton"] > button {
    background: #ffffff !important;
    color: #000000 !important;
    font-size: 1.05rem !important; font-weight: 700 !important;
    letter-spacing: 0.15em !important; text-transform: uppercase !important;
    padding: 0.82rem 2rem !important; border: 1px solid #ffffff !important;
    border-radius: 2px !important; width: 100% !important;
    box-shadow: 0 0 20px rgba(255,255,255,.05) !important;
    transition: all .2s !important;
    cursor: pointer !important;
    font-family: 'Noto Serif JP', serif !important;
}
[data-testid="stButton"] > button:hover  { background: #000000 !important; color: #ffffff !important; border: 1px solid #ffffff !important; }

/* Ready banner */
.ready-box {
    background: #000000; border: 1px solid #222222; border-radius: 2px;
    padding: 0.6rem 1rem; color: #ffffff; font-size: 0.88rem; margin-bottom: 0.6rem;
    letter-spacing: 0.05em; text-align: center;
    font-family: 'Noto Serif JP', serif !important;
}

/* Science card */
.sci-card {
    background: #050505; border-radius: 0;
    padding: 1.1rem 1.3rem; margin-top: 0.8rem;
    color: #52525b; font-size: 0.86rem; line-height: 1.8;
    border: 1px solid #1c1c1e;
}
.sci-card .hi { color: #d4d4d8; }
.sci-card .vi { color: #71717a; }
.sci-card .gr { color: #a1a1aa; }
.sci-card strong { font-family: 'Noto Serif JP', serif !important; color: #ffffff !important; }

/* Share section */
.share-section { text-align: center; margin-top: 1.2rem; margin-bottom: 0.5rem; }
.share-label { color: #3f3f46; font-size: 0.68rem; letter-spacing: 0.18em;
               text-transform: uppercase; margin-bottom: 0.65rem; }
.share-btn {
    display: inline-flex; align-items: center; gap: 0.45rem;
    background: #000000; border: 1px solid #1c1c1e;
    color: #71717a !important; font-size: 0.88rem; font-weight: 700;
    letter-spacing: 0.12em; padding: 0.65rem 1.8rem;
    border-radius: 2px; text-decoration: none;
    transition: all .2s;
}
.share-btn:hover {
    border-color: #ffffff; color: #fff !important; text-decoration: none;
}

/* Footer */
.na-footer {
    text-align: center; color: #27272a; font-size: 0.65rem;
    margin-top: 1.2rem; letter-spacing: 0.05em;
}

/* 和の最高級セパレーター（青海波）をよりくっきり表示 */
.wa-separator {
    background-image: url('data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA0OCA0OCIgd2lkdGg9IjQ4IiBoZWlnaHQ9IjQ4Ij4gPGcgZmlsbD0iIzMzMyI+IDxwYXRoIGQ9Ik0yNCAxM0MxMC4xIDEzIDAgMTkuMyAwIDI2czIwIDEzIDQ4IDBoLTQ4QzQwIDIwIDI4IDkgMjQgOXptMCA4TDEzIDE5YzAgNyAwIDEzIDEzIDEzczktNyAxMy0xM0wyNCAyMXoiLz4gPC9nPjwvc3ZnPg==');
    background-repeat: repeat-x;
    background-position: center;
    height: 14px;
    margin: 1.5rem 0 !important;
    opacity: 0.6;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Audio generation — NumPy-accelerated with Pure-Math Japanese 'Orin' Bell
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def _build_audio(freq_l: float, beat: float, freq_solf: int, duration_sec: int) -> bytes:
    freq_r = freq_l + beat
    total  = SAMPLE_RATE * duration_sec
    fade   = SAMPLE_RATE * FADE_SEC
    t = np.arange(total, dtype=np.float32)
    
    # 1. Binaural + Solfeggio Base
    env = np.ones(total, dtype=np.float32)
    env[:fade]  = np.linspace(0.0, 1.0, fade, dtype=np.float32)
    env[-fade:] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    
    tp = 2.0 * math.pi
    sf    = AMP_SOLFEGGIO * np.sin(tp * freq_solf * t / SAMPLE_RATE)
    left_signal  = AMP_BINAURAL * np.sin(tp * freq_l  * t / SAMPLE_RATE) + sf
    right_signal = AMP_BINAURAL * np.sin(tp * freq_r  * t / SAMPLE_RATE) + sf
    
    # 2. Synthesize Traditional Japanese 'Orin' Temple Bell
    orin_len = min(total, SAMPLE_RATE * 12)
    t_orin = np.arange(orin_len, dtype=np.float32) / SAMPLE_RATE
    
    orin_wave = (
        1.0 * np.sin(tp * freq_solf * t_orin) * np.exp(-0.22 * t_orin) +
        0.5 * np.sin(tp * (freq_solf * 1.98) * t_orin) * np.exp(-0.45 * t_orin) +
        0.3 * np.sin(tp * (freq_solf * 2.94) * t_orin) * np.exp(-0.85 * t_orin) +
        0.2 * np.sin(tp * (freq_solf * 4.02) * t_orin) * np.exp(-1.50 * t_orin)
    )
    orin_wave *= (1.0 + 0.28 * np.sin(tp * 2.5 * t_orin))
    
    orin_signal = np.zeros(total, dtype=np.float32)
    orin_signal[:orin_len] = orin_wave * 0.38
    orin_signal[-orin_len:] = orin_wave[::-1] * 0.15 
    
    orin_decay_len = min(total, SAMPLE_RATE * 2)
    t_orin_decay = np.arange(orin_decay_len, dtype=np.float32) / SAMPLE_RATE
    orin_decay_wave = orin_wave[:orin_decay_len] * np.exp(-1.5 * t_orin_decay) * 0.05
    for start_t in range(10 * SAMPLE_RATE, total - orin_decay_len, 10 * SAMPLE_RATE):
        orin_signal[start_t:start_t + orin_decay_len] += orin_decay_wave
    
    # 3. Master Mix & Render
    left  = (((left_signal * env) + orin_signal) * 32767).clip(-32768, 32767).astype(np.int16)
    right = (((right_signal * env) + orin_signal) * 32767).clip(-32768, 32767).astype(np.int16)
    
    stereo = np.empty(total * 2, dtype=np.int16)
    stereo[0::2] = left
    stereo[1::2] = right
    
    buf = io.BytesIO()
    with wave.open(buf, "w") as wf:
        wf.setnchannels(2); wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE); wf.writeframes(stereo.tobytes())
    return buf.getvalue()


# ===========================================================================
# 🎌 象徴的な「円相 (Enso)」のグラフィックを最上部に追加
# ===========================================================================
st.markdown('<div class="enso-container"><div class="enso-ring"></div></div>', unsafe_allow_html=True)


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
# ②  SELECTORS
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
# 🎌 お賽銭 (Osaisen) バッジの表示
# ===========================================================================
if "Osaisen" in dur_label:
    st.markdown(
        '<div class="osaisen-badge" translate="no">'
        'お賽銭 (Osaisen) — Extended entrainment for maximum neural depth.</div>',
        unsafe_allow_html=True,
    )

# ===========================================================================
# ⑤-dynamic  CSS per mode
# ===========================================================================
st.markdown(f"""
<style>
:root {{ --cycle: {m["cycle"]}s; }}
.breath-ring {{
    background: radial-gradient(circle at 38% 32%,
        {m["glow"]}0.85) 0%,
        rgba(20,20,20,0.35) 55%,
        rgba(0,0,0,0.00) 100%);
    animation: breathe {m["cycle"]}s cubic-bezier(0.45,0.05,0.55,0.95) infinite;
    box-shadow: 0 0 25px 4px {m["glow"]}0.15),
                0 0 50px 15px {m["glow"]}0.07),
                inset 0 0 15px 3px {m["glow"]}0.05);
}}
.affirm-text         {{ color: {m["accent"]}; text-shadow: 0 0 16px {m["glow"]}0.3); }}
.breath-label .inhale {{ color: {m["accent"]}; }}
.breath-label .exhale {{ color: {m["accent"]}aa; }}
.mode-desc            {{ background:{m["accent"]}05; color:{m["accent"]}; border:1px solid {m["accent"]}15; }}
.s-badge              {{ color: {m["accent"]}; }}
.sci-card             {{ border-left: 2px solid {m["accent"]}; }}
</style>
""", unsafe_allow_html=True)

# ===========================================================================
# ④  BREATHING SPHERE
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
    <div class="st-label">Left Ear</div>
    <div class="st-value">{int(m["freq_l"])} Hz</div>
    <div class="st-badge">Carrier</div>
  </div>
  <div class="stat-card">
    <div class="st-label">Right Ear</div>
    <div class="s-value">{freq_r_disp} Hz</div>
    <div class="st-badge">Carrier</div>
  </div>
  <div class="stat-card">
    <div class="st-label">Brain Target</div>
    <div class="st-value">{beat_disp} Hz</div>
    <div class="st-badge">{m["target"]}</div>
  </div>
  <div class="stat-card">
    <div class="st-label">Solfeggio</div>
    <div class="st-value">{m["solf_lbl"]}</div>
    <div class="st-badge">Stereo</div>
  </div>
</div>""", unsafe_allow_html=True)

# 伝統的な青海波文様セパレーター
st.markdown('<div class="wa-separator"></div>', unsafe_allow_html=True)

# ===========================================================================
# ⑦  ACTIVATE BUTTON
# ===========================================================================
if st.button("ACTIVATE YOUR SHIELD", use_container_width=True):

    # ⑧  AUDIO PLAYER
    with st.spinner(f"Synthesizing {duration_sec}s session..."):
        audio_bytes = _build_audio(m["freq_l"], m["beat"], m["solf"], duration_sec)

    st.markdown(
        '<div class="ready-box" translate="no">'
        '&#10003; Zen Alignment Initialized — Put on stereo headphones, close your eyes, and press play.'
        '</div>',
        unsafe_allow_html=True,
    )
    st.audio(audio_bytes, format="audio/wav")

    # ⑨  SCIENCE CARD (THE TIME SCIENCE)
    st.markdown(f"""
<div class="sci-card" translate="no">
  <strong>Science Behind This Session — {mode_key}</strong><br><br>
  
  <strong style="background:#111; padding:2px 6px; border-radius:2px;">⏱️ THE TIME SCIENCE (Why duration matters):</strong><br>
  <span class="hi">
    • <strong>Why not 1 minute?</strong> Human brains require <strong>at least 2 to 3 minutes</strong> of continuous acoustic exposure to physically synchronize (entrain) with binaural frequencies. A 1-minute session acts as an emergency psychological reboot, but true neural rewiring begins at the 3-minute mark.<br>
    • <strong>The Breath Cycle:</strong> At a 10-second traditional Zen breathing rhythm, a 1-minute trial allows for only 6 breaths—insufficient time to biochemically flush high-cortisol stress. Maximizing your session to 3 or 10 minutes optimizes the conscious neuro-reset and unlocks the profound placebo-belief effect.
  </span><br><br>

  <strong>Binaural Beat — {m['target']}:</strong><br>
  <span class="hi">Left ear {int(m['freq_l'])}&thinsp;Hz</span> &nbsp;|&nbsp;
  <span class="hi">Right ear {freq_r_disp}&thinsp;Hz</span> &nbsp;&rarr;&nbsp;
  <span class="vi">{beat_disp}&thinsp;Hz cortical entrainment into {m['target']}</span>.<br><br>
  
  <strong>Solfeggio & Sacred Resonance — {m['solf_lbl']}:</strong>&nbsp;
  <span class="gr">Pure {m['solf_lbl']} sine</span> layered into both channels for compounded neural reset.<br><br>
  
  <strong>Subliminal Affirmation — Active:</strong>&nbsp;
  <span class="hi">"{m['affirm']}"</span> flashes at peak inhale, imprinting directly on the subconscious.<br><br>
  
  <span style="color:#3f3f46;">{m['sci']}</span>
</div>""", unsafe_allow_html=True)

# ===========================================================================
# ⑨  SHARE BUTTON
# ===========================================================================
st.markdown('<div class="wa-separator"></div>', unsafe_allow_html=True) 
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
