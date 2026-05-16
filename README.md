# NEURO-AWAKENER v1.0

> **Hack your brainwaves. Escape burnout. In 60 seconds.**

A precision mental-tech web app that uses **binaural beats** and **solfeggio frequencies** — synthesized in pure Python math — to force-reset your neural oscillations and pull you out of burnout, stress, and mental fog.

No subscriptions. No plugins. Just physics and your headphones.

---

## The Science

Your brain is an oscillating system. When you're burned out, it gets stuck.

NEURO-AWAKENER delivers two slightly different sine waves — one to each ear — and your brainstem detects the frequency gap, generating a matching neural oscillation. This is called **binaural entrainment**.

Layered on top: a **solfeggio frequency** sine tone, cited in acoustic biology research as a carrier for cellular resonance and stress-hormone reduction.

The result: a compound waveform that pulls your cortex out of its burnout loop and into the target brainwave state.

---

## Three Precision Modes

| Mode | Binaural Target | Solfeggio | Breath Cycle | Use Case |
|---|---|---|---|---|
| **Deep Recovery** | 4 Hz Delta | 528 Hz | 6 s / 6 s | Extreme fatigue, sleep debt |
| **Stress Detox** | 6 Hz Theta | 432 Hz | 5 s / 5 s | Anger, anxiety, overwhelm |
| **Subconscious Awaken** | 10 Hz Alpha | 963 Hz | 4 s / 4 s | Mental clarity, creative flow |

---

## How It Works

```
Left Ear  →  200 Hz carrier
Right Ear →  200 + N Hz carrier   (N = target brainwave, e.g. 6 Hz)

Brainstem detects the N Hz gap → cortical entrainment
Solfeggio tone (e.g. 528 Hz)   → layered into both channels
Breathing guide                → visual pacing for vagal nerve activation
```

All audio is synthesized **on-demand in pure Python** (`wave`, `math`, `io` — zero heavy dependencies). The entire audio engine is a single parameterized function of sine waves.

---

## Stack

- **Frontend/Backend**: [Streamlit](https://streamlit.io/)
- **Audio synthesis**: Python standard library only (`wave`, `math`, `io`, `struct`)
- **Animations**: Pure CSS keyframes — no JavaScript animation libraries
- **Anti-translate layer**: `<meta name="google" content="notranslate">` + MutationObserver DOM lock

---

## Quick Start

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/neuro-awakener.git
cd neuro-awakener

# Install
pip install -r requirements.txt

# Run
streamlit run app.py
```

Open `http://localhost:8501` with **stereo headphones**.

---

## Deploy to Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo → select `app.py`
4. Click **Deploy**

No server configuration required. `requirements.txt` is the only config needed.

---

## Usage

1. Select your current intent from the dropdown
2. Put on **stereo headphones** (required for binaural effect)
3. Fix your gaze on the breathing light
4. Press **ACTIVATE YOUR SHIELD**
5. Breathe in sync with the light for 60 seconds

> Headphones are mandatory. Speakers mix the two channels before they reach your ears, which eliminates the binaural effect entirely.

---

## Disclaimer

This application is for wellness and relaxation purposes only. It is not a substitute for medical or psychological treatment. Do not use while driving or operating machinery.

---

*Built for the burned-out professionals of the world.*
