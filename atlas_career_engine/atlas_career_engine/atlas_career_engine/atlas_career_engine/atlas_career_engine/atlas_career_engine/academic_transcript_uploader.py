"""ATLAS Career - Academic Transcript Uploader (v6.2.0).

Allows candidates to upload their school results/certificates for verification.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TranscriptUpload:
    candidate_id: str
    file_name: str
    file_format: str
    extracted_gpa: float = 0.0
    is_verified: bool = False

class TranscriptUploader:
    def process_upload(self, transcript: TranscriptUpload) -> str:
        valid_formats = ["pdf", "jpg", "png"]
        if transcript.file_format.lower() not in valid_formats:
            return "ERROR: Invalid file format. Upload a PDF or Image."
            
        # Simulate OCR extraction
        transcript.extracted_gpa = 3.8 # Mock extracted value
        return f"UPLOADED: {transcript.file_name} successfully processed. Extracted GPA: {transcript.extracted_gpa}"

def self_test() -> bool:
    uploader = TranscriptUploader()
    doc = TranscriptUpload("C1", "my_transcript.pdf", "pdf")
    assert "UPLOADED" in uploader.process_upload(doc)
    
    bad_doc = TranscriptUpload("C2", "virus.exe", "exe")
    assert "ERROR" in uploader.process_upload(bad_doc)
    print("academic_transcript_uploader: OK")
    return True

if __name__ == "__main__": self_test()
