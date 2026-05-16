import wave
import struct
import math

SAMPLE_RATE = 44100
DURATION    = 60
FREQ_LEFT   = 200
FREQ_RIGHT  = 206
AMPLITUDE   = 0.7
FADE_SEC    = 3
OUTPUT      = "relax_test.wav"


def _envelope(i, total, fade_samples):
    if i < fade_samples:
        return i / fade_samples
    if i >= total - fade_samples:
        return (total - i) / fade_samples
    return 1.0


def generate():
    total = SAMPLE_RATE * DURATION
    fade  = SAMPLE_RATE * FADE_SEC

    buf = bytearray()
    chunk = SAMPLE_RATE  # 1秒ずつバッファに積む

    print("生成中 ... ", end="", flush=True)

    for sec in range(DURATION):
        for j in range(chunk):
            i = sec * chunk + j
            t = i / SAMPLE_RATE
            env = _envelope(i, total, fade)
            amp = AMPLITUDE * env

            left  = amp * math.sin(2 * math.pi * FREQ_LEFT  * t)
            right = amp * math.sin(2 * math.pi * FREQ_RIGHT * t)

            buf += struct.pack("<hh",
                               int(left  * 32767),
                               int(right * 32767))

        if (sec + 1) % 10 == 0:
            print(f"{sec + 1}秒", end=" ", flush=True)

    print()

    with wave.open(OUTPUT, "w") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(bytes(buf))

    size_mb = len(buf) / (1024 * 1024)
    print(f"\n[OK] {OUTPUT} を生成しました")
    print(f"  差分: {FREQ_RIGHT - FREQ_LEFT} Hz (シータ波)")
    print(f"  長さ: {DURATION} 秒  /  サイズ: {size_mb:.1f} MB")
    print(f"\n使い方: ヘッドフォン着用で再生してください。")


if __name__ == "__main__":
    generate()
