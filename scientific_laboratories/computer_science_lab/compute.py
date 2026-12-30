"""ATLAS computational laboratory utilities."""

from algorithms import mean


def calculate_gc_content(sequence):
    if not isinstance(sequence, str) or not sequence:
        raise ValueError("DNA sequence is required.")

    sequence = sequence.upper().replace(" ", "")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Invalid DNA sequence.")

    return ((sequence.count("G") + sequence.count("C"))
            / len(sequence)) * 100


def calculate_energy(mass, speed_of_light=299792458):
    if mass < 0 or speed_of_light <= 0:
        raise ValueError("Invalid physical quantities.")

    return mass * speed_of_light ** 2


def analyse_measurements(values):
    return {
        "count": len(values),
        "mean": mean(values),
        "minimum": min(values),
        "maximum": max(values),
    }
