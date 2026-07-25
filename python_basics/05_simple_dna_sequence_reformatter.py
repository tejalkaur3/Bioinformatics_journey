#Simple DNA Sequence Reformatter
def reformat_dna_sequence(dna_sequence):
    # Clean up any extra spaces and convert to uppercase
    cleaned_dna_sequence = dna_sequence.strip().upper()

    #Check if we received a sequence
    if len(cleaned_dna_sequence) > 0:
        #Convert DNA to RNA by replacing Thymine (T) with Uracil (U)
        rna_transcript = cleaned_dna_sequence.replace('T', 'U')

        #Reverse the sequence string
        reversed_dna = cleaned_dna_sequence[::-1]

        print("Cleaned DNA Sequence: ", cleaned_dna_sequence)
        print("RNA Version: ", rna_transcript)
        print("Reversed DNA Sequence: ", reversed_dna)
    else:
        print("Error: No DNA Sequence has been provided")

#Test run with a sequence
sample_dna_sequence = "atcaatgatcaacgtaagcttctaagcatgatcaaggtgctcacacagtttatccacaacctgagtggatgacatcaagataggtcgttgtatctccttcctctcgtactctcatgaccacggaaagatgatcaagagaggatgatttcttggccatatcgcaatgaatacttgtgacttgtgcttccaattgacatcttcagcgccatattgcgctggccaaggtgacggagcgggattacgaaagcatgatcatggctgttgttctgtttatcttgttttgactgagacttgttaggatagacggtttttcatcactgactagccaaagccttactctgcctgacatcgaccgtaaattgataatgaatttacatgcttccgcgacgatttacctcttgatcatcgatccgattgaagatcttcaattgttaattctcttgcctcgactcatagccatgatgagctcttgatcatgtttccttaaccctctattttttacggaagaatgatcaagctgctgctcttgatcatcgtttc"
reformat_dna_sequence(sample_dna_sequence)