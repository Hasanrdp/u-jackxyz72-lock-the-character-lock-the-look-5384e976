"""Lock the Character, Lock the Look.

Writes one dense, reusable AI-video formula to entry.txt: identity
anchors and a reference sheet keep the original hero recognizable in
every shot, one locked cloned voice keeps the sound constant, and a
fixed finish chain keeps the picture clean.
"""
import hashlib
import os

# Pinned output: any edit to FORMULA must update both values, so a
# changed entry can never ship silently.
EXPECTED_BYTES = 999
EXPECTED_SHA256 = "c7bd78e801fdb936110562f51fe98bc76a72c6397af4163010d1409ddcdb2513"

FORMULA = """LOCK THE CHARACTER: video formula
1 REF SHEET front/side/back/3-4+6 expressions, 1 seed=ref.png. Anchors verbatim every prompt: 'Pip, round face, teal bob hair, amber scarf, navy overalls, 3-head proportions, #0E7C7B/#F2A541/#1D3557'.
2 TEMPLATE [anchors]+[action]+[WS/MS/CU, lens, move]+[lighting]+[style]; NEGATIVE morphing face, outfit change, extra fingers, watermark.
3 CONTINUITY fixed seed/scene; image-to-video ref.png (character-ref 0.8) or LoRA (20 crops/800 steps/0.7); same wardrobe/props/background plate per set; N last frame=N+1 first, 0.5s handles.
4 VOICE 1 cloned voice locked (+2st, 150wpm, fixed EQ); <=12 words/5s; TTS first, animate to audio, lip-sync CU/MS only; ambience -30dB, music -12dB under dialogue, SFX on beats.
5 FINISH denoise>2x upscale>24-48fps interpolation; deflicker; re-roll broken 1s; export 1080x1920 H.264 CRF18, -14 LUFS.
FIX drift: ref up, motion down; outfit swap: wardrobe in negative; lip-sync off: shorten line; flicker/artifacts: CFG down+deflicker."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    data = FORMULA.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    print(len(FORMULA), "chars,", len(data), "bytes, sha256 pinned")


if __name__ == "__main__":
    main()
