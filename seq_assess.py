from __future__ import annotations
from typing import Any, Dict

# DNA Sequence Randomness Assessment
from Random_assessment import HP_GC, aPT_2D, aPT_3D, iIsing, LA_31

def run_assessment(enc_dna, model_name: str) -> Dict[str, Any]:
    model_name = model_name.strip()

    if model_name == "HP_GC":
        res = HP_GC(enc_dna)
        return _ensure_dict(res, default_key="HP_GC")

    elif model_name == "aPT_2D":
        res = aPT_2D(enc_dna)
        return _ensure_dict(res, default_key="aPT_2D")

    elif model_name == "aPT_3D":
        res = aPT_3D(enc_dna)
        return _ensure_dict(res, default_key="aPT_3D")

    elif model_name == "iIsing":
        res = iIsing(enc_dna)
        return _ensure_dict(res, default_key="iIsing")

    elif model_name == "LA_31":
        res = LA_31(enc_dna)
        return _ensure_dict(res, default_key="LA_31")

    else:
        raise ValueError(f"Unknown assess model: {model_name}")

def _ensure_dict(obj, default_key: str) -> Dict[str, Any]:
    if isinstance(obj, dict):
        return obj
    try:
        from collections.abc import Mapping
        if isinstance(obj, Mapping):
            return dict(obj)
    except Exception:
        pass
    return {default_key: obj}
