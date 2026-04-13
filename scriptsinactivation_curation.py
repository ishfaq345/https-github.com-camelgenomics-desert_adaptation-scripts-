#!/usr/bin/env python3
"""
Curate TOGA and PseudoChecker output for gene inactivation calls.
"""

import argparse
import pandas as pd

def parse_pseudochecker(pc_file):
    df = pd.read_csv(pc_file, sep="\t")
    # Keep rows with score >=4
    return df[df["score"] >= 4]["gene"].tolist()

def parse_toga(toga_file):
    df = pd.read_csv(toga_file, sep="\t")
    # Keep rows with classification "loss" or "uncertain_loss"
    return df[df["classification"].isin(["loss", "uncertain_loss"])]["gene"].tolist()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pseudochecker", required=True)
    parser.add_argument("--toga", required=True)
    parser.add_argument("--out", default="results/inactivated_genes.tsv")
    args = parser.parse_args()
    
    pc_genes = set(parse_pseudochecker(args.pseudochecker))
    toga_genes = set(parse_toga(args.toga))
    
    # High-confidence: present in both
    high_conf = pc_genes.intersection(toga_genes)
    # Also include those that are in one but manually confirmed (manual list)
    manual_curation = ["PLA2G2F"]  # example, actual from Table S5
    
    final = high_conf.union(manual_curation)
    
    df_out = pd.DataFrame({"gene": list(final), "source": ["both" if g in high_conf else "manual" for g in final]})
    df_out.to_csv(args.out, sep="\t", index=False)
    print(f"Identified {len(final)} high-confidence inactivated genes.")

if __name__ == "__main__":
    main()