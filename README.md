# FASTA File Parser

## Project Overview
A beginner-level bioinformatics project developed using Python and Biopython to analyse DNA sequences stored in FASTA format.

## Aim
To extract sequence identifiers, calculate sequence lengths and determine GC content percentages from FASTA files.

## Methodology
1. Imported Biopython modules.
2. Read FASTA files using `SeqIO.parse()`.
3. Extracted sequence IDs using `record.id`.
4. Calculated sequence lengths using `len(record.seq)`.
5. Calculated GC content using `gc_fraction()`.
6. Displayed the results in a formatted table.

## Technologies Used
- Python
- Biopython
- Visual Studio Code
- GitHub

## Sample Output

| Sequence ID | Length (bp) | GC Content |
|---|---:|---:|
| Sequence_1 | 12 | 41.67% |
| Sequence_2 | 8 | 50.00% |
| Sequence_3 | 6 | 0.00% |

## Applications
- DNA sequence analysis
- Basic genomic data processing
- Bioinformatics data handling

## Learning Outcomes
- Understanding FASTA file formats
- Reading biological sequence data using Biopython
- Calculating sequence length and GC content
- Working with Python libraries for bioinformatics

## Author
Nandana Shaji
