import math


class DeviceSignalModel:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def snr_db(self, signal_rms: float, noise_rms: float) -> dict[str, object]:
        if signal_rms <= 0 or noise_rms <= 0:
            return {
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "valid": False,
                "snr_db": None,
            }
        val = 20.0 * math.log10(signal_rms / noise_rms)
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "valid": True,
            "signal_rms": signal_rms,
            "noise_rms": noise_rms,
            "snr_db": round(val, 4),
            "research_only": True,
        }
