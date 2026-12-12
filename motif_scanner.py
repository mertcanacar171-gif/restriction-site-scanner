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


# Finds CpG runs of at least 4 repeats on both strands and returns (strand, 1-based position) tuples.
def find_cpg_runs(seq):
    hits = []
    pattern = r"(?:CG){4,}"

    for match in re.finditer(pattern, seq.upper()):
        hits.append(("+", match.start() + 1))

    rev_seq = reverse_complement(seq)
    seq_len = len(seq)
    for match in re.finditer(pattern, rev_seq):
        pos_minus = match.start() + 1
        match_len = len(match.group(0))
        pos_plus = seq_len - pos_minus - match_len + 2
        hits.append(("-", pos_plus))

    return hits



def scan_fasta(fasta_path, output_path):
    sequences = read_fasta(fasta_path)
    validate_sequences(sequences)

    all_motifs = {**ENZYMES, **BONUS_MOTIFS}

    with open(output_path, "w", encoding="utf-8") as out:
        out.write("sequence_name\tenzyme\tstrand\tposition\n")

        for seq_name, seq in sequences.items():
            for motif_name, motif in all_motifs.items():
                for pos in find_sites(seq, motif):
                    out.write(f"{seq_name}\t{motif_name}\t+\t{pos}\n")

                for pos in find_minus_strand_sites(seq, motif):
                    out.write(f"{seq_name}\t{motif_name}\t-\t{pos}\n")

            for strand, pos in find_cpg_runs(seq):
                out.write(f"{seq_name}\tCpG_run\t{strand}\t{pos}\n")


if __name__ == "__main__":
    scan_fasta(FASTA_FILE, OUTPUT_FILE)
