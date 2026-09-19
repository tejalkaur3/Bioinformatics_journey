def reverse_complement(sequence):
    """
    It generates the reverse complement of a DNA sequence.
    """
    clean_sequence = sequence.strip().upper()
    reverse_sequence = reverse(clean_sequence)
    return complement(reverse_sequence)

def reverse(sequence):
    """
    It reverses the input string using slicing
    """
    return sequence[::-1]

def complement(sequence):
    """
    It replaces each nucleotide with its complement base.
    """
    complement_sequence = ""
    for base in sequence:
        if base == "A":
            complement_sequence += "T"
        elif base == "T":
            complement_sequence += "A"
        elif base == "G":
            complement_sequence += "C"
        elif base == "C":
            complement_sequence += "G"
        else:
            complement_sequence += base #This will retain any ambiguous bases
    return complement_sequence

# Test sample
dna_sequence = "ATGTTGCATGTCACGTTTTATGTCACGTT"
print (f"Original Sequence : {dna_sequence}")
print (f"Reverse Sequence : {reverse_complement(dna_sequence)}")