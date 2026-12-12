LANGUAGE_VOICE_POOL = {
    "en": ["en-US-AvaNeural", "en-US-AndrewNeural", "en-GB-SoniaNeural", "en-GB-RyanNeural"],
    "fr": ["fr-FR-DeniseNeural", "fr-FR-HenriNeural"],
    "es": ["es-ES-ElviraNeural", "es-ES-AlvaroNeural"],
    "ar": ["ar-SA-ZariyahNeural", "ar-SA-HamedNeural"],
    "de": ["de-DE-KatjaNeural", "de-DE-ConradNeural"],
    "pt": ["pt-BR-FranciscaNeural", "pt-BR-AntonioNeural"],
    "zh": ["zh-CN-XiaoxiaoNeural", "zh-CN-YunxiNeural"],
    "hi": ["hi-IN-SwaraNeural", "hi-IN-MadhurNeural"],
    "yo": ["yo-NG-AdeolaNeural", "yo-NG-KunleNeural"],
    "ig": ["ig-NG-EzinneNeural", "ig-NG-ChineduNeural"],
    "ha": ["ha-NG-AminaNeural", "ha-NG-AbubakarNeural"],
}


def resolve_multilingual_voice(prof_id: int, language_code: str = "en") -> dict[str, object]:
    lang = language_code.lower().split("-")[0]
    pool = LANGUAGE_VOICE_POOL.get(lang, LANGUAGE_VOICE_POOL["en"])
    voice_id = pool[(prof_id - 1) % len(pool)]
    pitch_hz = ((prof_id % 7) - 3) * 3
    rate_pct = ((prof_id % 5) - 2) * 3
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "prof_id": prof_id,
        "language": lang,
        "voice_id": voice_id,
        "pitch": f"{pitch_hz:+d}Hz",
        "rate": f"{rate_pct:+d}%",
    }
