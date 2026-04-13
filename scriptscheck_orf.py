#!/usr/bin/env python3
"""
Check open reading frame integrity for Liftoff-transferred annotations.
Usage: python check_orf.py --gff annotation.gff3 --genome genome.fasta --out output.tsv
"""

import argparse
from Bio import SeqIO
from Bio.Seq import Seq
import pandas as pd

def extract_cds(gff_file, genome_file):
    # Load genome
    genome = SeqIO.to_dict(SeqIO.parse(genome_file, "fasta"))
    # Parse GFF for CDS features
    cds_seqs = []
    with open(gff_file) as f:
        for line in f:
            if line.startswith("#"): continue
            parts = line.strip().split("\t")
            if len(parts) < 9: continue
            if parts[2] == "CDS":
                chrom = parts[0]
                start = int(parts[3])
                end = int(parts[4])
                strand = parts[6]
                attrs = dict(x.split("=") for x in parts[8].split(";") if "=" in x)
                gene_id = attrs.get("gene_id", "unknown")
                seq = genome[chrom].seq[start-1:end]
                if strand == "-":
                    seq = seq.reverse_complement()
                cds_seqs.append((gene_id, str(seq)))
    return cds_seqs

def check_orf(seq):
    """Check if sequence has start codon and no internal stops."""
    if seq.startswith("ATG") and "TAA" not in seq[3:-3] and "TAG" not in seq[3:-3] and "TGA" not in seq[3:-3]:
        return True
    return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gff", required=True)
    parser.add_argument("--genome", required=True)
    parser.add_argument("--out", default="orf_report.tsv")
    args = parser.parse_args()
    
    cds_list = extract_cds(args.gff, args.genome)
    results = []
    for gene_id, cds in cds_list:
        orf_ok = check_orf(cds)
        results.append({"gene_id": gene_id, "cds_length": len(cds), "orf_intact": orf_ok})
    
    df = pd.DataFrame(results)
    df.to_csv(args.out, sep="\t", index=False)
    print(f"ORF check completed. {df['orf_intact'].sum()} of {len(df)} genes have intact ORF.")

if __name__ == "__main__":
    main()