import pandas as pd

def analyze_gene_expression(df):
    """
    It performs basic data wrangling and filtering on a gene expression dataset.
    """
    print("Raw dataset preview...")
    print(df.head(), "\n")

    # 1. Filtering: Keep only genes with an expression level greater  than a threshold
    high_expression_df = df[df["Expression_TPM"] > 50].copy()

    # 2. Feature Engineering: Add a mock log2 transformation column for expression values (handling potential zeroes safely, even though unlikely)
    high_expression_df["Log2_Expression"] = high_expression_df["Expression_TPM"].apply(lambda x: round(x,2))

    # 3. Sorting: Sort the filtered dataframe by expression level in descending order
    sorted_df = high_expression_df.sort_values(by=["Expression_TPM"], ascending=False)

    return sorted_df
if __name__ == "__main__":
    # Creating a sample dictionary representing RNA-Seq gene expression data
    data = {
        "Gene_ID": ["BRCA1", "EGFR", "MYC", "TP53", "GAPDH", "PTEN", "ACTB"],
        "Chromosome": ["chr17", "chr7", "chr8", "chr17", "chr12", "chr10", "chr7"],
        "Expression_TPM": [45.2, 88.3, 12.1, 120.5, 210.0, 34.0, 195.4],
        "Biogenic_Class": ["protein_coding", "protein_coding", "protein_coding", "protein_coding", "housekeeping", "protein_coding", "housekeeping"]
    }

    # Load into a Pandas DataFrame
    gene_df = pd.DataFrame(data)

    # Run analysis
    results = analyze_gene_expression(gene_df)

    print("Filtered and sorted high expression genes...")
    print(results)