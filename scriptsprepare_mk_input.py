#!/usr/bin/env python3
"""
Prepare input file for iMKT from VCF (polymorphism) and ancestral divergence counts.
"""

import argparse
import pandas as pd
import vcf

def parse_vcf(vcf_file):
    """Extract synonymous and non-synonymous polymorphism counts per gene."""
    # Simplified – real implementation uses ANNOVAR or similar.
    # Here we provide placeholder.
    return {}

def parse_divergence(div_file):
    """Read divergence counts (syn, nonsyn) per gene from PAML yn00 output."""
    df = pd.read_csv(div_file, sep="\t")
    return df.set_index("gene")[["syn_div", "nonsyn_div"]].to_dict(orient="index")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--vcf", required=True)
    parser.add_argument("--divergence", required=True)
    parser.add_argument("--candidate_genes", required=True)
    parser.add_argument("--out", default="imkt_input.txt")
    args = parser.parse_args()
    
    # Get candidate gene list
    candidates = [line.strip() for line in open(args.candidate_genes)]
    
    # Get polymorphism counts
    poly_counts = parse_vcf(args.vcf)
    # Get divergence counts
    div_counts = parse_divergence(args.divergence)
    
    # Write iMKT input format: gene  syn_poly  nonsyn_poly  syn_div  nonsyn_div
    with open(args.out, "w") as out:
        out.write("gene\tsyn_poly\tnonsyn_poly\tsyn_div\tnonsyn_div\n")
        for gene in candidates:
            if gene in poly_counts and gene in div_counts:
                out.write(f"{gene}\t{poly_counts[gene]['syn']}\t{poly_counts[gene]['nonsyn']}\t{div_counts[gene]['syn_div']}\t{div_counts[gene]['nonsyn_div']}\n")
    
    print(f"Prepared iMKT input for {len(candidates)} candidate genes.")

if __name__ == "__main__":
    main()