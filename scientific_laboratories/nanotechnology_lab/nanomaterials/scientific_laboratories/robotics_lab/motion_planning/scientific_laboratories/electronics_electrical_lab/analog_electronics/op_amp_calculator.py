"""ATLAS Electronics Lab - Op-Amp Calculator (v6.2.0)."""
VERSION = "6.2.0"

class OpAmpCalculator:
    @staticmethod
    def inverting_amplifier_gain(r_feedback: float, r_input: float) -> float:
        # Gain = -Rf / Rin
        if r_input <= 0: raise ValueError("Input resistor must be > 0.")
        return round(-(r_feedback / r_input), 4)

    @staticmethod
    def non_inverting_amplifier_gain(r_feedback: float, r_input: float) -> float:
        # Gain = 1 + (Rf / Rin)
        if r_input <= 0: raise ValueError("Input resistor must be > 0.")
        return round(1 + (r_feedback / r_input), 4)

def self_test() -> bool:
    assert OpAmpCalculator.inverting_amplifier_gain(10000, 1000) == -10.0
    assert OpAmpCalculator.non_inverting_amplifier_gain(10000, 1000) == 11.0
    print("op_amp_calculator: OK")
    return True

if __name__ == "__main__": self_test()
