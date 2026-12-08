import sys
import polars as pl

GENOME = 5_500_000
MIN_X, MAX_X, N = 60, 110, 40

df = pl.read_csv(sys.argv[1], separator='\t')

chosen = (
    df.filter(
        (pl.col("instrument_model") == "Illumina MiSeq")
        & (pl.col("library_layout") == "PAIRED")
        & (pl.col("fastq_ftp").str.count_matches(";") == 1)
        & pl.col("base_count").is_between(MIN_X * GENOME, MAX_X * GENOME)
    )
    .drop("fastq_aspera")
    .drop("fastq_galaxy")
    .sort("run_accession")
    .head(N)
)

chosen.write_csv(sys.argv[2], separator="\t")
print(f"{chosen.height} samples selected.")