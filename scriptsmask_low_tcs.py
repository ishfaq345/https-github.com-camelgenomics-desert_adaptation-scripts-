#!/usr/bin/env python3
"""
Mask alignment columns with TCS quality score below threshold.
Input: TCS output file (HTML or text) and alignment FASTA.
Output: masked alignment (replace low-quality columns with 'N' for DNA or 'X' for protein).
"""

import argparse
from Bio import AlignIO

def parse_tcs_scores(tcs_file):
    """Extract per-column scores from TCS output."""
    scores = []
    with open(tcs_file) as f:
        for line in f:
            if line.startswith("COL"):
                parts = line.split()
                scores.append(float(parts[-1]))
    return scores

def mask_alignment(alignment_file, scores, threshold, out_file, is_dna=True):
    align = AlignIO.read(alignment_file, "fasta")
    mask_char = 'N' if is_dna else 'X'
    for record in align:
        seq_list = list(str(record.seq))
        for i, score in enumerate(scores):
            if score < threshold:
                seq_list[i] = mask_char
        record.seq = "".join(seq_list)
    AlignIO.write(align, out_file, "fasta")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--alignment", required=True)
    parser.add_argument("--tcs", required=True)
    parser.add_argument("--threshold", type=float, default=5.0)
    parser.add_argument("--out", required=True)
    parser.add_argument("--dna", action="store_true", help="DNA alignment (default protein)")
    args = parser.parse_args()
    
    scores = parse_tcs_scores(args.tcs)
    mask_alignment(args.alignment, scores, args.threshold, args.out, is_dna=args.dna)

if __name__ == "__main__":
    main()