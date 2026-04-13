#!/bin/bash
# For each single-copy orthogroup, run codeml
for aln in results/alignments/*.pagan; do
    base=$(basename $aln .pagan)
    cp config/codeml.ctl .
    sed -i "s|seqfile = .*|seqfile = $aln|" codeml.ctl
    sed -i "s|treefile = .*|treefile = data/tree_foreground.nwk|" codeml.ctl
    codeml
    mv codeml.out results/paml/${base}.out
done