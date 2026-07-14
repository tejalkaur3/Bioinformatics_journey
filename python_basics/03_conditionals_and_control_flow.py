#Sequence Triage Script
def sequence_triage():
    print("--- Welcome to the Bioinformatics Sequence Triage Portal ---")
    print("Please specify the nucleic acid type of your input sample.")
    sample_type = input("Enter 'DNA' or 'RNA' to route your sample: ").strip().lower()
    if sample_type == "dna" or sample_type == "d":
        print("DNA template detected.")
        print("Initializing downstream Transcription Pipeline (DNA -> mRNA)...")
    elif sample_type == "rna" or sample_type == "r":
        print("RNA transcript detected.")
        print("Bypassing transcription. Initializing Translation and Protein Synthesis Pipeline...")
    else:
        print("Invalid sample type. Please enter 'DNA' or 'RNA'.")
        sequence_triage()

sequence_triage()