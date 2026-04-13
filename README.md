# Desert Adaptation Genomics – Camelid Comparative Genomics

This repository contains all scripts, workflows, and supplementary data for the manuscript:

**Cross‑Species Comparative Genomics Reveals Genetic Adaptations in the Desert Environment of Camels**  
Ahmad et al. (2025)

## Repository structure

- `Snakefile` – Main Snakemake workflow for full reproducibility.
- `config.yaml` – Configuration file with file paths and parameters.
- `scripts/` – Custom Python and Bash scripts for each analysis step.
- `data/` – Input data (species list, phylogenetic tree, etc.).
- `docs/` – Supplementary methods PDF.

## Requirements

- Snakemake ≥7.32
- Python ≥3.8 with packages: biopython, pandas, numpy, matplotlib
- Software listed in Supplementary Table S8 (OrthoFinder, PAML, PAGAN, etc.)

## Quick start

```bash
# Clone repository
git clone https://github.com/camelgenomics/desert_adaptation.git
cd desert_adaptation

# Run the full workflow (use dry-run first)
snakemake -n  # dry run
snakemake --cores 40 --use-conda