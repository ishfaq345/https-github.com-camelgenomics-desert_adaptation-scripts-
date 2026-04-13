#!/bin/bash
# Requires input orthogroup FASTA files
for og in results/orthofinder/Single_Copy_Orthologue_Sequences/*.fa; do
    base=$(basename $og .fa)
    pagan -d $og -t data/tree.nwk -o results/alignments/${base}.pagan -G -g 10 -e 1
done