"""DESI Infinity System - ATLAS Video Indexer (v6.2.0).

Indexes video content by extracting transcriptions and timestamps.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class IndexedVideo:
    video_id: str
    url: str
    transcript: str
    duration_sec: int

class VideoIndexer:
    def __init__(self) -> None:
        self.videos: List[IndexedVideo] = []

    def index_video(self, video: IndexedVideo) -> str:
        if video.duration_sec <= 0:
            return "ERROR: Video duration must be positive."
        self.videos.append(video)
        return f"VIDEO INDEXED: {video.url} ({video.duration_sec}s)."

    def search_transcripts(self, query: str) -> List[str]:
        q = query.lower()
        return [vid.url for vid in self.videos if q in vid.transcript.lower()]

def self_test() -> bool:
    indexer = VideoIndexer()
    indexer.index_video(IndexedVideo("V1", "atlas.ai/quantum.mp4", "Explaining quantum physics in 5 minutes.", 300))
    indexer.index_video(IndexedVideo("V2", "atlas.ai/biology.mp4", "How cells divide.", 200))
    
    assert len(indexer.search_transcripts("quantum")) == 1
    assert len(indexer.search_transcripts("cells")) == 1
    print("video_indexer: OK")
    return True

if __name__ == "__main__": self_test()
