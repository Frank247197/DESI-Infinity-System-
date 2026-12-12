"""DESI Infinity System - ATLAS Image Indexer (v6.2.0).

Indexes images using AI vision embeddings so users can search visually.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class IndexedImage:
    image_id: str
    url: str
    tags: List[str]
    vision_embedding: List[float]

class ImageIndexer:
    def __init__(self) -> None:
        self.images: List[IndexedImage] = []

    def index_image(self, image: IndexedImage) -> str:
        if len(image.vision_embedding) == 0:
            return "ERROR: Vision embedding required."
        self.images.append(image)
        return f"IMAGE INDEXED: {image.url} with {len(image.tags)} tags."

    def search_images(self, query_tag: str) -> List[str]:
        return [img.url for img in self.images if query_tag.lower() in [t.lower() for t in img.tags]]

def self_test() -> bool:
    indexer = ImageIndexer()
    indexer.index_image(IndexedImage("I1", "atlas.ai/cat.jpg", ["cat", "animal"], [0.1, 0.2]))
    indexer.index_image(IndexedImage("I2", "atlas.ai/dog.jpg", ["dog", "animal"], [0.3, 0.4]))
    
    assert len(indexer.search_images("animal")) == 2
    assert len(indexer.search_images("cat")) == 1
    print("image_indexer: OK")
    return True

if __name__ == "__main__": self_test()
