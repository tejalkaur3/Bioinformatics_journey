def frequent_words(text, k):
    words = []
    freq = frequency_map(text, k)
    if not freq:
        return words
    m = max(freq.values())
    for key in freq:
        if freq[key] == m:
            words.append(key)
    return words
def frequency_map(text, k):
    """
    It creates a frequency map (dictionary) of all k-mers of length k in the text.
    """
    freq = {}
    n = len(text)
    for i in range(n - k + 1):
        pattern = text[i : i + k]
        #If the pattern is already in our dictionary, its count will be incremented.
        if pattern in freq:
            freq[pattern] += 1
        else:
            freq[pattern] = 1
    return freq
#Test sample
sample_dna = "ATGTTGCATGTCACGTTTTATGTCACGTT"
k_mer_length = 4

print(f"Analyzing sequence for {k_mer_length}-mers...")
most_frequent = frequent_words(sample_dna, k_mer_length)
print(f"Most frequent {k_mer_length}-mers: {most_frequent}")