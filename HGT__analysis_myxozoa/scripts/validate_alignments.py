#!/usr/bin/env python3
"""
Validate FASTA alignments for BEAST2 analysis.
Checks for valid DNA characters, equal sequence lengths, and high ambiguity (N) content.
"""
import sys
from Bio import SeqIO

VALID_DNA = set("ACGTNacgtn-")

def validate_alignment(fasta_file):
    print(f"\n[*] Validating: {fasta_file}")
    records = list(SeqIO.parse(fasta_file, "fasta"))
    
    if not records:
        print(f"  [!] ERROR: Empty file.")
        return False

    lengths = [len(rec.seq) for rec in records]
    if len(set(lengths)) > 1:
        print(f"  [!] ERROR: Unequal sequence lengths found: {set(lengths)}")
        return False
    print(f"  [+] Alignment length: {lengths[0]} bp")

    for rec in records:
        seq = str(rec.seq).upper()
        invalid = set(seq) - VALID_DNA
        if invalid:
            print(f"  [!] ERROR in {rec.id}: Invalid characters {invalid}")
            return False
        
        n_count = seq.count('N')
        gap_count = seq.count('-')
        n_pct = (n_count / len(seq)) * 100
        
        if n_pct > 20:
            print(f"  [WARNING] {rec.id}: High ambiguity ({n_pct:.1f}% Ns). "
                  f"This sequence may be a masked protein or invalid DNA.")

    print(f"  [✓] {fasta_file} is valid.")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_alignments.py <file1.fasta> [file2.fasta ...]")
        sys.exit(1)
    
    all_valid = True
    for f in sys.argv[1:]:
        if not validate_alignment(f):
            all_valid = False
            
    if all_valid:
        print("\n[✓] All alignments passed validation.")
    else:
        print("\n[!] Some alignments failed. Check errors above.")
        sys.exit(1)