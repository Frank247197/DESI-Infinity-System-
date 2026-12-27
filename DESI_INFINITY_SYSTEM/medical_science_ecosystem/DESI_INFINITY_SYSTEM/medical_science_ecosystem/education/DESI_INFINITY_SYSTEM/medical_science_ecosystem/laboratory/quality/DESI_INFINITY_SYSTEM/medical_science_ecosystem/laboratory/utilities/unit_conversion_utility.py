"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Common laboratory unit conversions for research and educational modeling.
"""


def glucose_mg_dl_to_mmol_l(mg_dl: float) -> float:
    return round(mg_dl / 18.0182, 3)


def glucose_mmol_l_to_mg_dl(mmol_l: float) -> float:
    return round(mmol_l * 18.0182, 2)


def creatinine_mg_dl_to_umol_l(mg_dl: float) -> float:
    return round(mg_dl * 88.4, 2)
