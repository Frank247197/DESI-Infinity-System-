# Security notes

- Network downloads are disabled by default.
- Only HTTPS URLs without embedded credentials pass URL validation.
- Paths are constrained to the configured storage root.
- Downloads must be size-limited and manually authorized.
- Never commit API keys, access tokens, patient data or private datasets.
- Treat downloaded archives and model files as untrusted until scanned and reviewed.
