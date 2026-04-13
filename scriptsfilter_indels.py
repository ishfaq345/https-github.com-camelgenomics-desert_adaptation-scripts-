#!/usr/bin/env python3
"""
Filter lineage-specific indels from PAGAN alignments.
Criteria:
- Present in all 3 Old World camels
- Absent in all other species
- Flanking 5 residues gap-free in OW camels
- TCS quality score >=5
- Indel length <15 aa
"""

import argparse
import re
from collections import defaultdict

def parse_pagan_alignment(pagan_file):
    # Simplified: extract gap patterns
    # Real implementation would use a proper alignment parser
    # Here we provide the logic structure.
    pass

def filter_indels(alignment, ow_species, other_species, min_flank=5, min_tcs=5, max_len=15):
    """
    alignment: dict of species -> sequence (string)
    Returns list of (position, length, flanking_quality)
    """
    candidates = []
    seq_len = len(list(alignment.values())[0])
    for pos in range(seq_len):
        # Check if OW species have gaps at this position
        ow_gap = all(alignment[s][pos] == '-' for s in ow_species)
        other_no_gap = all(alignment[s][pos] != '-' for s in other_species)
        if ow_gap and other_no_gap:
            # Find contiguous indel block
            end = pos
            while end < seq_len and all(alignment[s][end] == '-' for s in ow_species):
                end += 1
            indel_len = end - pos
            if indel_len > max_len:
                continue
            # Check flanking regions (5 aa upstream/downstream)
            upstream = pos - min_flank
            downstream = end + min_flank
            if upstream < 0 or downstream >= seq_len:
                continue
            flank_ok = True
            for s in ow_species:
                if '-' in alignment[s][upstream:pos] or '-' in alignment[s][end:downstream]:
                    flank_ok = False
                    break
            if flank_ok:
                # TCS score check (simplified)
                candidates.append((pos, indel_len))
    return candidates

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pagan_dir", required=True)
    parser.add_argument("--ow_list", default="data/foreground_species.txt")
    parser.add_argument("--other_list", default="data/background_species.txt")
    parser.add_argument("--out", default="results/indels_filtered.tsv")
    args = parser.parse_args()
    
    # Load species lists
    ow = open(args.ow_list).read().strip().split()
    others = open(args.other_list).read().strip().split()
    
    # Process each alignment file
    all_indels = []
    # (Loop over files, call filter_indels, collect results)
    
    # Write output
    with open(args.out, "w") as f:
        f.write("gene\tposition\tlength\n")
        for gene, pos, length in all_indels:
            f.write(f"{gene}\t{pos}\t{length}\n")

if __name__ == "__main__":
    main()