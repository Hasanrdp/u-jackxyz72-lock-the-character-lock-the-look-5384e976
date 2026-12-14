# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Hasanrdp/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Hasanrdp/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty "Lock the Character, Lock the Look": one
reusable AI-video formula, held to 1,000 characters, that keeps an
original animated character recognizable across scenes, shots,
expressions and poses with one constant voice.

## How it works

`main.py` (Python 3.13, standard library only) writes the formula to
`/output/entry.txt`. The output is deterministic: 999 characters,
999 bytes, pinned by SHA-256 inside the program, so any accidental
edit to the formula fails loudly instead of shipping silently.

The formula itself is five numbered locks plus a fix list:

1. A character reference sheet and identity anchors (face, hair,
   outfit, palette, proportions) pasted verbatim into every prompt.
2. A scene/shot prompt template with slots for character, action,
   camera, lighting and style, plus a negative prompt.
3. Continuity rules: fixed seed, reference image or LoRA, wardrobe,
   prop and background consistency, frame-matched transitions.
4. Sound: one locked cloned voice, dialogue timing, lip-sync,
   ambience, music ducking and SFX on action beats.
5. Finish: denoise, 2x upscale, frame interpolation, deflicker and
   export settings, then a troubleshooting checklist for drift,
   outfit swaps, lip-sync and flicker.

## Run

```sh
python3 main.py
```
