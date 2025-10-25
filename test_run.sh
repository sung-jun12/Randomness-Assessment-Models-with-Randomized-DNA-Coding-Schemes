#!/usr/bin/env bash
set -euo pipefail

INPUT_IMAGE="./data/input/01.bmp"
OUTPUT_DIR="./data/output"
ENC_SCH="Rinf-B16"   # Mapping|Rinf-B16|Rinf-B4|R2-B15|R1-B12|R0-B9|R0-B3|Rinf-P16|R1-P16
ASS_MOD="aPT_2D"     # HP_GC|aPT_2D|aPT_3D|iIsing|LA_31

mkdir -p "$OUTPUT_DIR"

python main.py \
  --input_image "$INPUT_IMAGE" \
  --output_dir "$OUTPUT_DIR" \
  --encoding_scheme "$ENC_SCH" \
  --assess_model "$ASS_MOD" \
  --verbose
