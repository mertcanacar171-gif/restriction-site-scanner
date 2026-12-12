import re
from fasta_tools import read_fasta, validate_sequences
from motifs import find_sites
from strands import reverse_complement, find_minus_strand_sites

FASTA_FILE = "sequences.fasta"
OUTPUT_FILE = "results.tsv"

ENZYMES = {
    "EcoRI": "GAATTC",
    "BamHI": "GGATCC",
    "HindIII": "AAGCTT",
    "HincII": "GTYRAC",
    "HinfI": "GANTC",
}

BONUS_MOTIFS = {
    "PolyA_signal": "AATAAA",
}
