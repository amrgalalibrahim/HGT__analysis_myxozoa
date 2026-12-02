#!/usr/bin/env python3
"""
Reciprocal Best Hit (RBH) Analysis using BLASTN.
Finds orthologs between Myxozoa (Query) and Fungi (Database).
"""
import os
import sys
import argparse
import subprocess
from Bio import SeqIO

def run_blast(query, db, outfmt="6 qseqid sseqid pident length evalue bitscore"):
    """Run blastn and return parsed hits."""
    cmd = [
        "blastn", "-query", query, "-db", db,
        "-outfmt", outfmt, "-evalue", "1e-5", "-max_target_seqs", "1"
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip().split('\n') if result.stdout.strip() else []
    except subprocess.CalledProcessError as e:
        print(f"[!] BLAST Error: {e.stderr}")
        return []

def parse_hits(hits):
    """Parse BLAST tabular output into a dictionary."""
    best_hits = {}
    for line in hits:
        if not line: continue
        parts = line.split('\t')
        qseqid, sseqid, evalue = parts[0], parts[1], parts[4]
        best_hits[qseqid] = (sseqid, float(evalue))
    return best_hits

def main():
    parser = argparse.ArgumentParser(description="Run Reciprocal Best Hit analysis.")
    parser.add_argument("--query", required=True, help="Myxozoa FASTA file")
    parser.add_argument("--db", required=True, help="Fungi FASTA file")
    parser.add_argument("--output", default="rbh_results.tsv", help="Output TSV file")
    args = parser.parse_args()

    # 1. Forward BLAST: Query -> DB
    print("[*] Running Forward BLAST (Query -> DB)...")
    fwd_hits = parse_hits(run_blast(args.query, args.db))
    
    # 2. Reverse BLAST: DB -> Query
    print("[*] Running Reverse BLAST (DB -> Query)...")
    rev_hits = parse_hits(run_blast(args.db, args.query))

    # 3. Find Reciprocal Best Hits
    rbh_count = 0
    with open(args.output, 'w') as f:
        f.write("Query_ID\tSubject_ID\tForward_Evalue\tReverse_Evalue\n")
        for qseq, (sseq, fwd_eval) in fwd_hits.items():
            if sseq in rev_hits and rev_hits[sseq][0] == qseq:
                f.write(f"{qseq}\t{sseq}\t{fwd_eval}\t{rev_hits[sseq][1]}\n")
                rbh_count += 1

    print(f"[✓] Found {rbh_count} Reciprocal Best Hits. Saved to {args.output}")

if __name__ == "__main__":
    main()