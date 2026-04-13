#!/bin/bash
# Transfer annotations from alpaca to llama
liftoff -g data/annotations/Vicugna_pacos.gff3 \
        -o results/liftoff/Lama_glama.gff3 \
        -p 20 -copies -u -flank 5 \
        data/genomes/Lama_glama.fasta \
        data/genomes/Vicugna_pacos.fasta