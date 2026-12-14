"""Lock the Character, Lock the Look entry.

Writes the Pip character-lock formula: identity anchors, reference
sheet, shot template, continuity, voice, QC and troubleshooting,
all inside the 1000-character gate.
"""

import os

FORMULA = """CHARACTER LOCK 'Pip' (original): teal fox, cream muzzle, bent left ear, amber eyes, mustard scarf, 3-head proportions, palette #0E7C7B/#FFF3D6/#E9A13B.
1 REF SHEET: front/side/back/3-4 + 6 expressions + outfit/prop sheet, saved @PipRef; never rebuild identity from text alone.
2 EVERY SHOT: '@PipRef, same face/bent ear/scarf/palette, [action], [shot size, 35mm], [lighting], soft 3D storybook --seed 4217 --cref @PipRef --cw 90; negative: extra limbs, outfit change, new markings, text.'
3 CONTINUITY: fixed seed + style LoRA 0.7; shot N starts from shot N-1's last frame; wardrobe/props/backgrounds locked; change only action, camera or emotion.
4 VOICE: one TTS voice ID, pitch +2, rate 0.95, same EQ; lines 8 words max, phoneme lip-sync; music ducked -12dB, one SFX library.
5 QC: check ear/scarf/eyes each shot; temporal denoise, interpolate 24-48fps, upscale 2x; export 1080x1920 H.264, -14 LUFS.
FIX: drift -> raise --cw, re-anchor @PipRef; flicker -> lower motion; lip drift -> shorten lines."""
MAX_CHARS = 1000


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("gate: control characters are not allowed")
    for anchor in ("@PipRef", "--seed", "lip-sync", "FIX:"):
        if anchor not in text:
            raise ValueError("formula missing section: " + anchor)
    return text.encode("utf-8")


def main():
    payload = validate(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("character lock formula written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
