\# Restriction Site \& Motif Scanner



\## How to Run

1\. Place your multi-FASTA file (`sequences.fasta` containing `NM\_000546`, `NM\_007294`, `NM\_000518`) in the project root directory.

2\. Run the main program using Python 3:

&#x20;  ```bash

&#x20;  python motif\_scanner.py



Tasks and Roles

Member 1 (\[Mert Can Acar]): fasta\_tools.py — Reading FASTA files into a dictionary and validating sequences with re.fullmatch.



Member 2 (\[Furkan Turhan]): motifs.py — Converting IUPAC motifs to regular expressions (iupac\_to\_regex) and finding overlapping 1-based positions (find\_sites).



Member 3 (\[Vaha Dipçin]): strands.py — Computing reverse complements (reverse\_complement) and mapping minus-strand matches back to plus-strand coordinates.



Member 4 (4. üye): motif\_scanner.py \& README.md — Integrating all modules, scanning restriction sites and bonus motifs (polyadenylation signals and CpG runs), formatting results.tsv, and writing documentation.

