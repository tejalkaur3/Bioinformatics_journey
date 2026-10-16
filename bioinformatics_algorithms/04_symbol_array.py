def symbol_array(genome, symbol):
    """
    Constructs a symbol array for a circular genome using an efficient sliding window.
    """
    array = {}
    n = len(genome)
    window_length = n // 2

    # Extend the genome to handle circular wrapping
    extended_genome = genome + genome[0:window_length]

    # Initialize the first window
    array[0] = pattern_count(genome[0:window_length], symbol)

    # Slide the window across the genome
    for i in range(1,n):
        # Start with the previous window's count
        array[i] = array[i-1]

        # Remove the contribution of the character sliding out of the window on the left
        if extended_genome[i-1] == symbol:
            array[i] -= 1

        # Add the contribution of the character sliding into the window on the right
        if extended_genome[i + window_length - 1] == symbol:
            array[i] += 1
    return array

def pattern_count(extended_genome, symbol):
    count = 0
    for i in range(len(extended_genome)):
        if extended_genome[i : i + len(symbol)] == symbol:
            count += 1
    return count

# Test sample
test_genome = "AAAAGAGT"
test_symbol = "A"
print(f"Genome : {test_genome}")
print(f"Symbol Array for {test_genome} : {symbol_array(test_genome, test_symbol)}")