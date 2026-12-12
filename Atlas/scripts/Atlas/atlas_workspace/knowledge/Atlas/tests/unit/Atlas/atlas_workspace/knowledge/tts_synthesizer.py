from pathlib import Path
import asyncio
import edge_tts


class AtlasTTSSynthesizer:
    def __init__(self, out_dir: str = "Atlas/atlas_workspace/cache/faculty_audio"):
        self.version = "v6.2.0"
        self.out_dir = Path(out_dir)

    async def synthesize_async(
        self, text: str, voice_id: str, out_file: str, rate: str = "+0%", pitch: str = "+0Hz"
    ) -> Path:
        dest = Path(out_file)
        dest.parent.mkdir(parents=True, exist_ok=True)
        comm = edge_tts.Communicate(text=text, voice=voice_id, rate=rate, pitch=pitch)
        await comm.save(str(dest))
        return dest

    def synthesize(
        self, text: str, voice_id: str, filename: str, rate: str = "+0%", pitch: str = "+0Hz"
    ) -> Path:
        target = self.out_dir / filename
        return asyncio.run(self.synthesize_async(text, voice_id, str(target), rate=rate, pitch=pitch))
