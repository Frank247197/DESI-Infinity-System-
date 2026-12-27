"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Optical interconnect routing paired with electronic control and ADC readout.
"""

from typing import Dict


def convert_optical_to_electronic(wavelength_nm: float, power_mw: float, adc_bits: int = 12) -> Dict[str, object]:
    levels = (1 << max(1, adc_bits)) - 1
    quantized = min(levels, max(0, int((power_mw / 10.0) * levels)))
    return {
        "wavelength_nm": wavelength_nm,
        "power_mw": power_mw,
        "quantized_code": quantized,
    }
