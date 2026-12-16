# ATLAS integration boundary

ATLAS may query approved catalogue metadata through `AtlasResourceBridge`.
The bridge is a retrieval helper, not a model trainer and not a clinical decision engine.
Retrieved documents must preserve provenance and limitations. ATLAS should cite resource
IDs and sources in generated research summaries, distinguish evidence levels, and request
human review for medical or safety-critical use.
