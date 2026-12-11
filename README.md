# Antimicrobial (AMR)

> **Antimicrobial & Antimycobacterial Resistance (AMR) Genomics: Machine Learning, Deep Learning, and Curated Benchmarks**  
> Part of the **[omicgene](https://github.com/omicgene)** computational biology & AI research organization.

---

## 1. Core Problem
Conventional culture-based Antimicrobial Susceptibility Testing (AST) takes days to weeks
(especially for slow-growing *Mycobacterium tuberculosis*). Predicting drug resistance and
quantitative MICs directly from whole-genome sequencing (WGS) while minimizing **Very Major
Errors (false-susceptible predictions)** is critical for clinical deployment.

## 2. Massive Open Datasets
- **CRyPTIC Compendium:** 12,289+ *M. tuberculosis* genomes with quantitative MICs across 13 drugs.
- **BV-BRC / PATRIC:** 100,000+ pan-bacterial WGS isolates with standardized AST labels.
- **CARD & ResFinder:** Curated resistance determinant ontologies and SNP catalogs.
- **NCBI Pathogen Detection:** Global clinical surveillance isolates.

## 3. HPC Model Architecture
Multi-path CNNs, Graph Attention Networks (GATs) over variant/pangenome graphs, and
genomic foundation models with uncertainty quantification for clinical VME control.

## 4. Curated Literature Library
See [`papers/INDEX.md`](papers/INDEX.md) for the 2015–2025 chronological AMR ML/DL benchmark library.

## 5. Quickstart (Local & HPC)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest tests/ -v
```
