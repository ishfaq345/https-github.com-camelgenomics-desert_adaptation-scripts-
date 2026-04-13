#!/usr/bin/env python3
"""
Parse reciprocal BLAST results for sensitivity analysis.
Input: BLAST output in format 6 (qseqid, sseqid, pident, length, qcovs)
Output: Table with mean identity and coverage per gene across three species.
"""

import argparse
import pandas as pd
from collections import defaultdict

def parse_blast(blast_file):
    data = defaultdict(list)
    with open(blast_file) as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) < 5: continue
            qseqid = parts[0]
            pident = float(parts[2])
            qcovs = float(parts[4])
            data[qseqid].append((pident, qcovs))
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--blast_llama", required=True)
    parser.add_argument("--blast_guanaco", required=True)
    parser.add_argument("--blast_vicugna", required=True)
    parser.add_argument("--out", default="results/blast_sensitivity.tsv")
    args = parser.parse_args()
    
    blast_files = [args.blast_llama, args.blast_guanaco, args.blast_vicugna]
    all_data = {}
    for bf in blast_files:
        species = bf.split("_")[1]  # crude extraction
        all_data[species] = parse_blast(bf)
    
    # Combine across species
    results = []
    genes = set()
    for d in all_data.values():
        genes.update(d.keys())
    
    for gene in genes:
        identities = []
        coverages = []
        for sp, data in all_data.items():
            if gene in data:
                # Take best hit (max identity)
                best = max(data[gene], key=lambda x: x[0])
                identities.append(best[0])
                coverages.append(best[1])
        mean_id = sum(identities)/len(identities) if identities else 0
        mean_cov = sum(coverages)/len(coverages) if coverages else 0
        results.append({"Gene": gene, "Mean_identity": mean_id, "Mean_coverage": mean_cov})
    
    df = pd.DataFrame(results)
    df.to_csv(args.out, sep="\t", index=False)
    print(f"Saved {len(df)} genes to {args.out}")

if __name__ == "__main__":
    main()