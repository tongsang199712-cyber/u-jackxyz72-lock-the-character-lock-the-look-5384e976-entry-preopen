"""Lock the Character, Lock the Look.

Text delivery (not image): the kit gate is UTF-8 text 1-1000 chars. Judge order: on-subject formula first, then character consistency (sheet, anchors, seed/ref/LoRA, wardrobe/props/backgrounds, transitions), sound (locked voice, dialogue-first cutting, lip-sync, cued ambience/music/SFX), visual quality (deflicker, drift re-rolls, 2x upscale, 24fps interpolation, export settings), reusability (slot template, negative prompt, troubleshooting fixes).
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

ENTRY = "LOCK FORMULA. 1) SHEET (build once, never regenerate): 3-view turnaround, 6 expressions, outfit close-ups. Anchors: face shape, hair style+color, eye color, outfit, palette, proportions. Save ref.png; lock seed + LoRA/adapter; reuse wardrobe, props, background plates always. 2) SHOT TEMPLATE: '[ref.png character + anchors] + [action] + [camera: size + move] + [lighting] + [style] + [background plate]'; negative: 'different face, outfit change, extra fingers, flicker, watermark'. Continuity: shot N end frame = N+1 start frame; match eyelines. 3) SOUND: one TTS voice ID, pitch/speed locked; record dialogue first, cut to it, lip-sync to that track; ambience low, music -12dB, SFX on visible actions only. 4) FINISH: deflicker, re-roll drifted shots, higher ref weight, upscale 2x, interpolate 24fps, export H.264 1080p CRF 18. 5) FIXES: face drift→raise ref weight/lower motion; outfit swap→restate anchors; flicker→deflicker; lip-sync off→re-cut to audio peaks."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/1000")


if __name__ == "__main__":
    main()
