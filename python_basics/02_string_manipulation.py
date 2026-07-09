#Index
fifth_letter = "BIOINFORMATICS"[4]
print(fifth_letter)

#Some string methods
dna_sequence = "CTGCTTCGCCCGCCGGACCGGCCTCGTGATGGGGTCTGCTTCGCCCGCCGGA"
print(len(dna_sequence))
print(dna_sequence.lower())
print(dna_sequence.upper())
pi = 3.14
print (str(pi))
adenine_count = dna_sequence.count("A")

#Input
starting_sequence = "CTG"
ending_sequence = "GGA"
print(f"The DNA sequence {dna_sequence} starts with {starting_sequence} and ends with {ending_sequence}")

#Concatenation
exon = "ATCG"
intron = "GGTA"
full_gene = exon + intron
print(f"The full combined sequence is: {full_gene}")

#Import
from datetime import datetime
now = datetime.now()
print (now.year)
print (now.month)
print (now.day)
print(f"This DNA sequence was last referred on: {now}")
print(f"{now.month:02d}/{now.day:02d}/{now.year:04d} {now.hour:02d}:{now.minute:02d}:{now.second:02d}")