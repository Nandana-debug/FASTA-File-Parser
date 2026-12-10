
# FASTA File Parser
# Aim: Extract sequence ID, length and GC content
# from a FASTA file using Biopython.

# Step 1: Import required Biopython modules
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

# Step 2: Specify the FASTA input file
fasta_file = "sample_sequences.fasta"

# Step 3: Read and parse the FASTA file
try:
    records_found = False

    print("\nFASTA File Analysis")
    print("-------------------")
    print(f"{'Sequence ID':<20} {'Length (bp)':<15} {'GC Content (%)'}")
    print("-" * 55)

    for record in SeqIO.parse(fasta_file, "fasta"):

        records_found = True

        # Step 4: Extract sequence ID
        sequence_id = record.id

        # Step 5: Calculate sequence length
        sequence_length = len(record.seq)

        # Step 6: Calculate GC content
        gc_content = gc_fraction(record.seq) * 100

        # Step 7: Display results
        print(
            f"{sequence_id:<20} "
            f"{sequence_length:<15} "
            f"{gc_content:.2f}%"
        )

    if not records_found:
        print("No FASTA sequences found in the file.")

except FileNotFoundError:
    print("Error: FASTA file not found.")
    print("Check the file name and folder location.")
