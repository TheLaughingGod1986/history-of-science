#!/usr/bin/env python3
"""Locked Orbit channel voice — British Ben Orbit Narrator (IVC).

Import these constants in every VO generator. Do not swap voice_id without an
explicit channel-voice change request.
"""
from __future__ import annotations

VOICE_NAME = "Ben Orbit Narrator"
VOICE_ID = "kDch6ACCIpqgQ0NsU9kk"
VOICE_ACCENT = "British (Ben IVC)"
MODEL_ID = "eleven_v3"

# Production lock (V003 / V004). Keep as the base for every part.
LEGACY_VOICE_SETTINGS = {
    "stability": 0.34,
    "similarity_boost": 0.78,
    "style": 0.42,
    "speed": 1.04,
    "use_speaker_boost": True,
}
# Existing generators and pickups retain their historical pace.
VOICE_SETTINGS = LEGACY_VOICE_SETTINGS
# Ben, 11 Dec 2026 (J5550): Orbit A; HOS and Field Order History D.
NATURAL_VOICE_SETTINGS = {**LEGACY_VOICE_SETTINGS, "stability": 0.5, "style": 0.30, "speed": 0.98}
STORYTELLER_VOICE_SETTINGS = {**LEGACY_VOICE_SETTINGS, "stability": 0.0, "style": 0.55, "speed": 1.00}
CHANNEL_LONG_SETTINGS = {"owb": STORYTELLER_VOICE_SETTINGS, "ww2": NATURAL_VOICE_SETTINGS,
                         "hos": NATURAL_VOICE_SETTINGS}

LONG_VOICE_SETTINGS = NATURAL_VOICE_SETTINGS


# HOS speed (27 Sep 2026, STUDIO_PLAYBOOK.md §4 "Speed and length"): record every part at the
# base 1.04. eleven_v3 ignores speed settings above 1.04 (HOS 004 v03/v04 takes), so a take that
# runs long is shortened after recording: trim pauses to ~0.6 s, then atempo <= 1.06.
# Measure every take with 00_Brand/Channel-Setup/tools/vo_check.py.


def settings_for_part(part: int) -> dict:
    """VOICE_SETTINGS for this part. Every part uses the base speed 1.04."""
    return dict(VOICE_SETTINGS)


DESCRIPTION = (
    "Warm, articulate British educational narrator with calm authority, "
    "cinematic curiosity and restrained mystery. Quietly dramatic — never "
    "theatrical, never trailer-like."
)

# Append to every Gemini Veo / Seedance prompt (never ElevenLabs Image & Video for new CG).
# Video models often invent American narration — never use that audio.
# Channel VO = ElevenLabs Ben Orbit Narrator only (VOICE_ID above).
CG_SILENT_AUDIO_BLOCK = (
    "SILENT PICTURE ONLY: no dialogue, no narration, no voiceover, no spoken "
    "words, no lip sync speech, no American or any-language talking. No announcer. "
    "Mute or ambient space soundscape only if the model requires an audio track. "
    "Channel voiceover is added later in edit (British Ben Orbit Narrator)."
)

CG_PREFACE = (
    "Premium cinematic 3D animation, educational space documentary. Soft warm "
    "key light on Orbit, cool scientific accents, shallow depth of field, "
    "continuous subtle hover. Full character motion — not a still with light "
    "wiggle. " + CG_SILENT_AUDIO_BLOCK + " "
)
