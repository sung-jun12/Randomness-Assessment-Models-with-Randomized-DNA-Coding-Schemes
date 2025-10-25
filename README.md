# Quantitative Assessment of Randomized DNA Base Sequences Using Multi-Model Physical Analysis for High-Fidelity Data Storage

This project implements a quantitative framework for evaluating base sequence randomness and optimizing randomized DNA sequence design rules for DNA-based data storage. Using three physics-inspired models—the active particle trajectory, inverse Ising, and 3-input 1-output logic algorithm systems—the pipeline analyzes the encoding schemes with different homopolymer constraints to assess sequence randomness, GC balance, and stability.

Input data samples derived from Fashion MNIST dataset located in "data/input/".

The complete DNA coding and sequence randomness assessment workflow follows:
File reading(Binarization) -> DNA Encoding (binary->DNA base sequence) -> DNA Decoding (DNA base sequence -> binary) -> Saving reconstructed file
-> Encoded DNA sequence randomness assessment


## Install Requirements

pip install -r requirements.txt


## Running 

python main.py \
  --input_image ./data/input/01.bmp \
  --output_dir ./data/output \
  --encoding_scheme Rinf-B16 \   # Mapping|Rinf-B16|Rinf-B4|R2-B15|R1-B12|R0-B9|R0-B3|Rinf-P16|R1-P16
  --assess_model aPT_2D \        # HP_GC|aPT_2D|aPT_3D|iIsing|LA_31
  --verbose


## Outputs

Encoded DNA sequence : ./data/output/01.dna
Reconstructed File : ./data/output/01.bmp


## Notes

Fashion MNIST (test file in data/input) copyrights  licenses are separate from this repository’s license.


## Cite
