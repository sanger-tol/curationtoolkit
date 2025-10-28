import click
import re


def validate_teloseq(ctx, param, value):
    if re.match("^[ATCG]+$", value):
        return value
    else:
        raise click.BadParameter("Telo sequence invalid.")


input_fasta = click.argument(
    "input_fasta", 
    nargs=1,
    type=click.Path(exists=True)
)
input_files = click.argument(
    "input_files", 
    nargs=-1,
    type=click.Path(exists=True)
)
read_type = click.option(
    "--read_type",
    type=click.Choice(["ont", "illumina", "hifi"]),
    default="hifi",
    help="The type of longread data you are utilising, e.g., ont, illumina, hifi.",
)
sample = click.option(
    "--sample",
    type=str,
    help="Sample is the naming prefix of the output files, e.g. iyTipFemo.",
)
teloseq = click.option(
    "--teloseq",
    type=str,
    default="TTAGGG",
    callback=validate_teloseq,
    help="A telomeric sequence.",
)
aligner = click.option(
    "--aligner",
    type=click.Choice(["bwamem2", "minimap2"]),
    default="bwamem2",
    help="The aligner you wish to use for the coverage generation, defaults to bwamem2 \
    but minimap2 is also supported.",
)
map_order = click.option(
    "--map_order",
    type=click.Choice(["length", "unsorted"]),
    default="unsorted",
    help="Hi-C map scaffold order, input either length or unsorted.",
)
multi_mapping = click.option(
    "--multi_mapping",
    type=click.IntRange(0, 10),
    default=0,
    help="Level of multi-mapping read filtering to perform whilst building the pretext map.",
)
all_output = click.option(
    "--all_output/--only_ingested_pretextmaps",
    default=False,
    help="An option to output all maps + accessory files, the default will only output the \
        pretextmaps where ingestion has occured.",
)
outdir = click.option(
    "--outdir", 
    type=click.Path(exists=True, file_okay=False),
    help="Set output directory for run."
)
input_fasta_idx = click.option(
    "--input_fasta_idx",
    type=click.Path(exists=True),
    help="Set fasta index"
)
alignment_bin = click.option(
    "--alignment_bin", 
    type=click.Path(exists=True, dir_okay=False),
    help="Set alignment bin files from previous run."
)
agp = click.option(
    "--agp",
    type=click.Path(exists=True, dir_okay=False),
    help="Supply pretext agp"
)
