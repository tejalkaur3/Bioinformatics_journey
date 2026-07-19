#Phred Q-score interpreter
def interpret_phred_score(q_score):
    """
    Interprets NGS Phred quality scores and translates them into actionable data assessments.
    """
    if q_score >= 40:
        return "Q40: Outstanding (We're looking at a 99.99% accuracy rate, meaning maybe 1 error in 10000 bases. Perfect for variant calling.)"
    elif q_score >= 30:
        return "Q30: Excellent (At 99.9% accuracy i.e. 1 error in 1000. This is standard high quality data ready for downstream."
    elif q_score >= 20:
        return "Q20: Acceptable (It hits the 99% accuracy mark, but a 1 in 100 error rate means you might see some noise in tricky genomic regions."
    elif q_score >= 10:
        return "Q10: Poor quality (A 90% accuracy rate with 1 error in evry 10 bases. It is heavily contaminated with sequencing artifacts. Proceed with caution."
    else:
        return "Unacceptable quality (Completely unusable data with error rate too high to distinguish real biological signals from machine noise. sample must be re-run."

#Testing sample sequence reads
print(interpret_phred_score(37)) #Returns the standard Q30 response
print(interpret_phred_score(9)) #Returns the unusable data response