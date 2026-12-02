# Prepare databases
makeblastdb -in data/fungal_proteins.fasta -dbtype prot
makeblastdb -in data/myxozoa_proteins.fasta -dbtype prot

# Run RBH analysis
python scripts/rbh_analysis.py \
    --query data/myxozoa_query.fasta \
    --db data/fungal_proteins.fasta \
    --output results/rbh_results.tsv