import re
import numpy as np
from dataclasses import dataclass
from typing import Callable, Dict

# DNA Coding Schemes
from DNA_coding_base import *
from DNA_coding_period import *

@dataclass(frozen=True)
class Scheme:
    r_tag: str   
    family: str  
    param: int | None  

_SCHEME_RE = re.compile(r"^(R(?:\d+|inf))-(B|P)(\d+)$|^(Mapping)$")

def parse_scheme(s: str) -> Scheme:
    m = _SCHEME_RE.fullmatch(s)
    if not m:
        raise ValueError(f"Invalid scheme string: {s}")
    if m.group(4):  # Mapping
        return Scheme(r_tag="Rinf", family="Mapping", param=None)
    r_tag, fam, num = m.group(1), m.group(2), m.group(3)
    return Scheme(r_tag=r_tag, family=fam, param=int(num))


# Randomized DNA Base Sequence Design Rule Rn-B# (i.e., Rinf-B16, Rinf-B4, R2-B15, R1-B12, R0-B9, R0-B3)
_ENCODERS_B: Dict[str, Dict[int, Callable]] = {
    "Rinf": {16: lambda bits: Encoding_Rinf_B16(Conversion('1'+bits,16)), # '1'-padding to prevent data loss during base-conversion
              4: lambda bits: Encoding_Rinf_B4(Conversion('1'+bits,4))},
    "R2":   {15: lambda bits: Encoding_R2_B15(Conversion('1'+bits,15))},
    "R1":   {12: lambda bits: Encoding_R1_B12(Conversion('1'+bits,12))},
    "R0":   {9:  lambda bits: Encoding_R0_B9(Conversion('1'+bits,9)),
              3:  lambda bits: Encoding_R0_B3(Conversion('1'+bits,3))},
}
_DECODERS_B: Dict[str, Dict[int, Callable]] = {
    "Rinf": {16: lambda dna: Deconversion(Decoding_Rinf_B16(dna),16)[1:],
              4: lambda dna: Deconversion(Decoding_Rinf_B4(dna),4)[1:]},
    "R2":   {15: lambda dna: Deconversion(Decoding_R2_B15(dna),15)[1:]},
    "R1":   {12: lambda dna: Deconversion(Decoding_R1_B12(dna),12)[1:]},
    "R0":   {9:  lambda dna: Deconversion(Decoding_R0_B9(dna),9)[1:],
              3:  lambda dna: Deconversion(Decoding_R0_B3(dna),3)[1:]},
}

# Randomized DNA Base Sequence Design Rule Rn-P# (i.e., Rinf-P16, R1-P16)
def _enc_p(r_tag: str, param: int, bits: np.ndarray):
    if r_tag == "Rinf":
        return Rinf_encoding(bits, param)  
    elif r_tag == "R1":
        if param != 16:
            raise ValueError("Only R1-P16 specified in your snippet.")
        return R1_encoding(bits)         
    else:
        raise ValueError(f"Unsupported P-family tag: {r_tag}")

def _dec_p(r_tag: str, param: int, dna):
    if r_tag == "Rinf":
        return Rinf_decoding(dna, param)
    elif r_tag == "R1":
        if param != 16:
            raise ValueError("Only R1-P16 specified in your snippet.")
        return R1_decoding(dna)
    else:
        raise ValueError(f"Unsupported P-family tag: {r_tag}")

def encode_bits(bits: np.ndarray, scheme_str: str):
    sc = parse_scheme(scheme_str)
    if sc.family == "Mapping":
        return Encoding_Mapping(bits)
    if sc.family == "B":
        try:
            return _ENCODERS_B[sc.r_tag][sc.param](bits)
        except KeyError:
            raise ValueError(f"Unsupported B scheme: {scheme_str}")
    if sc.family == "P":
        if sc.param is None:
            raise ValueError("P-family requires numeric param (e.g., Rinf-P16)")
        return _enc_p(sc.r_tag, sc.param, bits)
    raise ValueError(f"Unknown family: {sc.family}")

def decode_to_bits(dna, scheme_str: str):
    sc = parse_scheme(scheme_str)
    if sc.family == "Mapping":
        return Decoding_Mapping(dna)
    if sc.family == "B":
        try:
            return _DECODERS_B[sc.r_tag][sc.param](dna)
        except KeyError:
            raise ValueError(f"Unsupported B scheme: {scheme_str}")
    if sc.family == "P":
        if sc.param is None:
            raise ValueError("P-family requires numeric param (e.g., Rinf-P16)")
        return _dec_p(sc.r_tag, sc.param, dna)
    raise ValueError(f"Unknown family: {sc.family}")
