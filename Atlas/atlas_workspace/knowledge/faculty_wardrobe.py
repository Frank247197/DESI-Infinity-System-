DEFAULT_OUTFITS = {
    "medical": ["surgical_scrubs", "white_lab_coat", "clinical_formal"],
    "academic": ["academic_blazer", "lecture_suit", "smart_casual"],
}


class FacultyWardrobe:
    def __init__(self):
        self.version = "v6.2.0"

    def get_outfit(self, prof_id: int, category: str = "academic", outfit_index: int = 0) -> dict[str, object]:
        pool = DEFAULT_OUTFITS.get(category, DEFAULT_OUTFITS["academic"])
        chosen = pool[outfit_index % len(pool)]
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "outfit": chosen,
            "available_outfits": pool,
        }
