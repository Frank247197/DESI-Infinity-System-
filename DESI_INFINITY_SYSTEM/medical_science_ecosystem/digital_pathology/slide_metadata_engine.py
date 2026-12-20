from dataclasses import dataclass


@dataclass(frozen=True)
class SlideMetadata:
    slide_id: str
    specimen_type: str
    stain: str
    magnification: str
    educational_only: bool = True


class SlideMetadataEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.slides: dict[str, SlideMetadata] = {}

    def register_slide(self, slide_id: str, specimen_type: str, stain: str, magnification: str = "40x") -> dict[str, object]:
        meta = SlideMetadata(
            slide_id=slide_id,
            specimen_type=specimen_type,
            stain=stain,
            magnification=magnification,
            educational_only=True,
        )
        self.slides[slide_id] = meta
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "slide": meta.__dict__,
            "clinical_authorization": False,
        }
