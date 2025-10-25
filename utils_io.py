import numpy as np
from PIL import Image
from pathlib import Path

def read_file(path: str) -> bytes:
    p = Path(path)
    with p.open("rb") as f:
        return f.read()


def save_to_image(raw_bytes: bytes, out_path: str, size: tuple[int,int], mode: str="L"): # mode "L": 8-bit grayscale
    img = Image.frombytes(mode, size, raw_bytes)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)


def save_dna_sequence(enc_dna, out_path: str, wrap: int = None, header: str = "ENCODING"):
    from pathlib import Path
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)

    if not isinstance(enc_dna, str):
        try:
            enc_dna = "".join(map(str, enc_dna))
        except Exception:
            enc_dna = str(enc_dna)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f">{header}\n")
        if wrap and wrap > 0:
            for i in range(0, len(enc_dna), wrap):
                f.write(enc_dna[i:i+wrap] + "\n")
        else:
            f.write(enc_dna + "\n")


def bytes_to_bits(b: bytes):
    return ''.join(f'{byte:08b}' for byte in b)


def bits_to_bytes(bit_string: str) -> bytes:
    if len(bit_string) % 8 != 0:
        bit_string = bit_string[:len(bit_string) - (len(bit_string) % 8)]
    return bytes(int(bit_string[i:i+8], 2) for i in range(0, len(bit_string), 8))