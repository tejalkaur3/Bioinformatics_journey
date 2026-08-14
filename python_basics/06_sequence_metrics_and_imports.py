import math #Standard math import for numerical rounding

def calculate_gc_skew(g_count,c_count):
    """
    It calculates GC Skew: (G-C)/(G+C)
    It is used to identify replication origin sites in bacterial genomes.
    """
    total_bases = g_count + c_count
    if total_bases == 0:
        return 0.0
    else:
        return (g_count - c_count) / total_bases

def summarize_read_lengths(read_lengths):
    """
    It summarizes Phred quality scores or bread lengths using standard Python built-ins.
    """
    # Safety check to ensure that the received data is valid
    if type(read_lengths) != list or len(read_lengths) == 0:
        return "Error: Read length data must be a list which is not empty"

    lowest_score = min(read_lengths)
    highest_score = max(read_lengths)
    total_score = sum(read_lengths)

    #Now average score needs to be calculated and rounded down to the nearest integer.
    avg_score = total_score // len(read_lengths)

    return lowest_score, highest_score, avg_score

def profile_sequence_read(sequence, quality_scores):
    """
    This is the master function which pulls together sequence composition metrics and quality score summaries for a single read.
    """
    clean_seq = sequence.strip().upper()
    g_count = clean_seq.count('G')
    c_count = clean_seq.count('C')

    gc_skew = calculate_gc_skew(g_count,c_count)
    min_q, max_q, avg_q = summarize_read_lengths(quality_scores)

    print("Sequence Quality And Profile Report")
    print(f"Sequence length : {len(clean_seq)}")
    print(f"GC skew : {round(gc_skew,4)}")
    print(f"Min : {min_q}, Max : {max_q}, Avg : {avg_q}")

#Testing out a sample read
sample_dna = "ACAACTATGCATACTATCGGGAACTATCCT"
sample_phred_scores = [32, 33, 34, 35, 36, 37, 38, 39, 40]
profile_sequence_read(sample_dna, sample_phred_scores)