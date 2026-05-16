import streamlit as st
import io
import wave
import math

SAMPLE_RATE = 44100
DURATION    = 60
FREQ_LEFT   = 200
FREQ_RIGHT  = 206
AMPLITUDE   = 0.70
FADE_SEC    = 3

st.set_page_config(
    page_title="Burnout Shield",
    page_icon=":shield:",
    layout="centered",
)

st.markdown("""
<style>
* { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }

.stApp {
    background: linear-gradient(160deg, #06090f 0%, #0d1220 60%, #0a0d1a 100%);
    color: #c9d6e8;
}

.bs-title {
    font-size: 2.8rem;
    font-weight: 800;
    text-align: center;
    letter-spacing: 0.03em;
    background: linear-gradient(135deg, #38bdf8 0%, #818cf8 55%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.3rem;
}
.bs-sub {
    text-align: center;
    color: #475569;
    font-size: 0.9rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-bottom: 2rem;
}
.bs-desc {
    text-align: center;
    color: #94a3b8;
    font-size: 1rem;
    line-height: 1.9;
    margin-bottom: 2.2rem;
    max-width: 520px;
    margin-left: auto;
    margin-right: auto;
}

[data-testid="stMetric"] {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 0.9rem 1rem;
    text-align: center;
}
[data-testid="stMetricLabel"] { color: #64748b !important; font-size: 0.78rem; letter-spacing: 0.06em; }
[data-testid="stMetricValue"] { color: #e2e8f0 !important; font-size: 1.45rem; font-weight: 700; }
[data-testid="stMetricDelta"] { color: #818cf8 !important; font-size: 0.78rem; }

div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #38bdf8 0%, #818cf8 50%, #a78bfa 100%);
    color: #fff;
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: 0.18em;
    padding: 1rem 2rem;
    border: none;
    border-radius: 60px;
    width: 100%;
    transition: opacity .2s, transform .15s;
    box-shadow: 0 0 36px rgba(99, 102, 241, .4);
}
div[data-testid="stButton"] > button:hover  { opacity: .86; transform: translateY(-2px); }
div[data-testid="stButton"] > button:active { transform: translateY(0); }

.ready-box {
    background: #0d1f12;
    border: 1px solid #166534;
    border-radius: 10px;
    padding: 0.8rem 1.1rem;
    color: #4ade80;
    font-size: 0.95rem;
    margin-bottom: 0.8rem;
}

.how-card {
    background: #0f172a;
    border-left: 3px solid #38bdf8;
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.2rem;
    margin-top: 1.2rem;
    color: #94a3b8;
    font-size: 0.93rem;
    line-height: 1.75;
}
.how-card strong { color: #38bdf8; }
.how-card .hi    { color: #e2e8f0; }
.how-card .vi    { color: #a78bfa; }

.bs-footer {
    text-align: center;
    color: #1e293b;
    font-size: 0.72rem;
    margin-top: 3rem;
    letter-spacing: 0.04em;
}

hr { border-color: #1e293b !important; }
</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def _build_audio() -> bytes:
    total  = SAMPLE_RATE * DURATION
    fade   = SAMPLE_RATE * FADE_SEC
    two_pi = 2 * math.pi
    step_l = two_pi * FREQ_LEFT  / SAMPLE_RATE
    step_r = two_pi * FREQ_RIGHT / SAMPLE_RATE

    buf  = bytearray(total * 4)
    view = memoryview(buf).cast('h')

    for i in range(total):
        if i < fade:
            env = i / fade
        elif i >= total - fade:
            env = (total - i) / fade
        else:
            env = 1.0

        amp = AMPLITUDE * env * 32767
        view[i * 2]     = int(amp * math.sin(step_l * i))
        view[i * 2 + 1] = int(amp * math.sin(step_r * i))

    wav_buf = io.BytesIO()
    with wave.open(wav_buf, "w") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(bytes(buf))
    return wav_buf.getvalue()


# UI
st.markdown('<div class="bs-title">Burnout Shield</div>', unsafe_allow_html=True)
st.markdown('<div class="bs-sub">Force-reset your brainwaves in 60 seconds</div>', unsafe_allow_html=True)

st.markdown("""
<div class="bs-desc">
  For exhausted professionals worldwide.<br>
  Put on stereo headphones and press START.<br>
  The <strong style="color:#a78bfa;">6 Hz Theta wave</strong> will do the rest.
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Left Ear",  "200 Hz", "Carrier tone")
with c2:
    st.metric("Right Ear", "206 Hz", "Carrier tone")
with c3:
    st.metric("Brain Target", "6 Hz", "Theta wave")

st.markdown("---")

if st.button("⚡  START SHIELD", use_container_width=True):
    with st.spinner("Synthesizing your personal Theta session..."):
        audio_bytes = _build_audio()

    st.markdown(
        '<div class="ready-box">&#10003; &nbsp; Ready &mdash; press play below. Headphones required.</div>',
        unsafe_allow_html=True,
    )
    st.audio(audio_bytes, format="audio/wav")

    st.markdown("""
<div class="how-card">
  <strong>How Binaural Beats Work</strong><br>
  Your left ear hears <span class="hi">200 Hz</span> and your right ear hears
  <span class="hi">206 Hz</span> &mdash; two pure sine waves, slightly offset.<br>
  Your brainstem detects the <span class="vi">6 Hz gap</span> and generates a matching
  neural oscillation, entraining your brain into the
  <strong>Theta state (4&ndash;8 Hz)</strong> &mdash; the same deep rhythm
  reached during meditation and creative flow.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="bs-footer">
  Stereo headphones required &nbsp;|&nbsp;
  Not a substitute for medical care &nbsp;|&nbsp;
  Do not use while driving or operating machinery
</div>
""", unsafe_allow_html=True)
