# Curation ToolKit

## Introduction

The Curation ToolKit is a set of methods to aid Tree of Life genome curators. Its initial purpose is to launch builds of Hi-C maps currently being curated, so can make use of existing files to speed up the process.

## Installation
Add .env file to project directory:
```
JIRA_URL=https://jira.sanger.ac.uk
JIRA_TOKEN=<JIRA API TOKEN>

WORKFLOW_NF_TREEVAL=<PATH/TO/WORKFLOW/main.nf>
WORKFLOW_NF_CURATION_PRETEXT=<PATH/TO/WORKFLOW/main.nf>
WORKFLOW_NF_ZIPPYPRETEXT=<PATH/TO/WORKFLOW/main.nf>

```
For building:

[`uv`](https://docs.astral.sh/uv/) is recommended for installing Python and
managing virtual environments. After
[installing `uv`](https://docs.astral.sh/uv/getting-started/installation/), install Python, *e.g.*
```sh
uv python install 3.13
```

Then all that's required to install dependencies and run commands is:

```sh
uv sync
source .venv/bin/activate
export UV_ENV_FILE=.env
```


## Usage
To launch Hi-C build, provide JIRA ticket id and a new assembly fasta
```sh
uv run ctk <JIRA_TICKET_ID> hic-build <INPUT_FASTA_PATH>
```

Raw input files (such as CRAM) are loaded by populating the inputs from previous TREEVAL runs or from the assembly yaml. These can be overriden in the command line.

For more details on optional parameters and arguments:
```sh
input_files "List of cram or fasta.gz"
--read_type "The type of longread data you are utilising, e.g., ont, illumina, hifi."
--sample "Sample is the naming prefix of the output files, e.g. iyTipFemo."
--teloseq "A telomeric sequence."
--aligner "The aligner you wish to use for the coverage generation, defaults to bwamem2 but minimap2 is also supported."
--map_order "Hi-C map scaffold order, input either length or unsorted."
--multi_mapping "Level of multi-mapping read filtering to perform whilst building the pretext map."
--all_output/--only_ingested_pretextmaps "An option to output all maps + accessory files, the default will only output the pretextmaps where ingestion has occured."
--outdir "Set output directory for run."
--input_fasta_idx "Set fasta index"
--alignment_bin "Set alignment bin files from previous run."
--agp "Supply pretext agp"
```

## Output

A output/working directory will be created at run location, or provided output directory using 
```sh
--output_dir
```