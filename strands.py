from motifs import find_sites

COMPLEMENT_MAP = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C",
    "N": "N",
}


# Returns the reverse complement of a DNA sequence.
def reverse_complement(seq):
    return "".join(COMPLEMENT_MAP.get(base, base) for base in reversed(seq.upper()))


# Searches the minus strand for a motif and converts hits back to 1-based plus strand coordinates.
def find_minus_strand_sites(seq, motif):
    rev_seq = reverse_complement(seq)
    minus_positions = find_sites(rev_seq, motif)
    seq_len = len(seq)
    motif_len = len(motif)
    plus_positions = [seq_len - pos - motif_len + 2 for pos in minus_positions]
    return sorted(plus_positions)

if __name__ == "__main__":
    print("Minus strand hits on + coordinates:", find_minus_strand_sites("AAGAATTCTT", "GAATTC"))
