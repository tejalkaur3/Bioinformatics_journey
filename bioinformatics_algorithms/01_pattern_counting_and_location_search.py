# Pattern Counting and Location Search (k-mer search)
def pattern_count(text, pattern):
    """
    Counts the occurrence of a specific k-mer pattern within a genome sequence.
    """
    count = 0
    positions = []
    #Slide a window across the text sequence
    for i in range(len(text) - len(pattern) + 1):
        if text[i : i + len(pattern)] == pattern:
            count += 1
            positions.append(i)
    return count, positions
# Testing using a segment from Vibrio cholerae oriC region
sequence = "ATCAATGATCAACGTAAGCTTCTAAGCATGATCAAGGTGCTCACACAGTTTATCCACAACCTGAGTGGATGACATCAAGATAGGTCGTTGTATCTCCTTCCTCTCGTACTCTCATGACCACGGAAAGATGATCAAGAGAGGATGATTTCTTGGCCATATCGCAATGAATACTTGTGACTTGTGCTTCCAATTGACATCTTCAGCGCCATATTGCGCTGGCCAAGGTGACGGAGCGGGATTACGAAAGCATGATCATGGCTGTTGTTCTGTTTATCTTGTTTTGACTGAGACTTGTTAGGATAGACGGTTTTTCATCACTGACTAGCCAAAGCCTTACTCTGCCTGACATCGACCGTAAATTGATAATGAATTTACATGCTTCCGCGACGATTTACCTCTTGATCATCGATCCGATTGAAGATCTTCAATTGTTAATTCTCTTGCCTCGACTCATAGCCATGATGAGCTCTTGATCATGTTTCCTTAACCCTCTATTTTTTACGGAAGAATGATCAAGCTGCTGCTCTTGATCATCGTTTC"
kmer_pattern = "TGATCA"

# Output the frequency of the motif
match_count, match_positions = pattern_count(sequence, kmer_pattern)
print(f"Pattern {kmer_pattern} was found {match_count} times.")
print(f"Index positions: {match_positions}")