import argparse
import hashlib
from pathlib import Path
import json

from utils_io import read_file, bytes_to_bits, bits_to_bytes, save_dna_sequence
from dna_pipeline import encode_bits, decode_to_bits
from seq_assess import run_assessment


def run_pipeline(src_path: str, out_dir: str, scheme: str, assess_model: str, out_name: str):
    # -------------------- File Reading with Binarization --------------------
    raw = read_file(src_path)
    bits = bytes_to_bits(raw)

    # -------------------- DNA Encoding --------------------
    enc_dna = encode_bits(bits, scheme)

    out_dir_p = Path(out_dir)
    out_dir_p.mkdir(parents=True, exist_ok=True)
    dna_path = out_dir_p / (Path(out_name).stem + ".dna")
    save_dna_sequence(enc_dna, str(dna_path), header=f"{scheme}")

    # -------------------- DNA Decoding with Data Reconstruction --------------------
    recovered_bits = decode_to_bits(enc_dna, scheme)
    recovered_bytes = bits_to_bytes(recovered_bits)

    out_path = out_dir_p / out_name
    with out_path.open("wb") as f:
        f.write(recovered_bytes)

    def sha256(b: bytes) -> str:
        return hashlib.sha256(b).hexdigest()

    src_hash = sha256(raw)
    rec_hash = sha256(recovered_bytes)
    identical = (src_hash == rec_hash)

    # -------------------- Sequence Randomness Assessment --------------------
    metrics = run_assessment(enc_dna, assess_model)

    def _json_default(o):
        try:
            import numpy as np 
            if isinstance(o, np.generic):
                return o.item()
            if isinstance(o, np.ndarray):
                return o.tolist()
        except Exception:
            pass
        return str(o)

    # Save results in json
    metrics_path = out_dir_p / (Path(out_name).stem + f"_{assess_model}.json")
    with metrics_path.open("w", encoding="utf-8") as f:
        json.dump({
            "scheme": scheme,
            "assess_model": assess_model,
            "metrics": metrics,
            "input_sha256": src_hash,
            "recovered_sha256": rec_hash,
            "identical": identical,
            "encoded_dna_path": str(dna_path),
            "recovered_path": str(out_path),
        }, f, ensure_ascii=False, indent=2, default=_json_default)

    return {
        "encoded_dna_path": str(dna_path),
        "recovered_path": str(out_path),
        "metrics_path": str(metrics_path),
        "identical": identical,
    }


def build_parser():
    p = argparse.ArgumentParser(description="DNA coding pipeline with sequence randomness assessment")
    p.add_argument("--input_image", required=True, type=str, help="path to input file (e.g., BMP)")
    p.add_argument("--output_dir", required=True, type=str, help="directory to write outputs")
    p.add_argument("--encoding_scheme", required=True, type=str,
                   help='Mapping | Rinf-B16 | Rinf-B4 | R2-B15 | R1-B12 | R0-B9 | R0-B3 | Rinf-P16 | R1-P16')
    p.add_argument("--assess_model", required=True, type=str,
                   choices=["HP_GC", "aPT_2D", "aPT_3D", "iIsing", "LA_31"])
    p.add_argument("--output_name", type=str, default=None,
                   help="output filename. default: <input_basename>_recovered<same_ext>")
    p.add_argument("--verbose", action="store_true")
    return p


def main():
    args = build_parser().parse_args()
    in_path = Path(args.input_image)
    if not args.output_name:
        ext = in_path.suffix or ".bin"
        args.output_name = f"{in_path.stem}{ext}"

    res = run_pipeline(
        src_path=str(in_path),
        out_dir=args.output_dir,
        scheme=args.encoding_scheme,
        assess_model=args.assess_model,
        out_name=args.output_name,
    )

    if args.verbose:
        print("=== Pipeline Result ===")
        for k, v in res.items():
            print(f"{k}: {v}")
        if not res["identical"]:
            print("[WARN] Input and recovered bytes differ. (Lossy/noisy or non-bijective mapping may be expected.)")

if __name__ == "__main__":
    main()