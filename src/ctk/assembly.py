from typing import List, Dict


class Assembly:

    @property
    def assembly_fasta(self) -> str:
        return self._assembly_fasta

    @property
    def cram(self) -> List[str]:
        return self._cram

    @property
    def reads(self) -> List[str]:
        return self._reads

    @property
    def read_type(self) -> str:
        return self._read_type

    @property
    def sample(self) -> str:
        return self._sample

    @property
    def telo_motif(self) -> str:
        return self._telo_motif

    @property
    def aligner(self) -> str:
        return self._aligner

    @property
    def map_order(self) -> str:
        return self._map_order

    @property
    def tolid(self) -> str:
        return self._tolid

    @property
    def assem_level(self) -> str:
        return self._assem_level

    @property
    def assem_version(self) -> int:
        return self._assem_version

    @property
    def latin_name(self) -> str:
        return self._latin_name

    @property
    def defined_class(self) -> str:
        return self._defined_class

    @property
    def project_id(self) -> str:
        return self._project_id
    
    @property
    def kmer_length(self) -> str:
        return self._kmer_length
    
    @property
    def kmer_profile(self) -> str:
        return self._kmer_profile
    
    @property
    def alignment_genesets(self) -> str:
        return self._alignment_genesets

    @property
    def selfcomp_motif_len(self) -> int:
        return self._selfcomp_motif_len

    @property
    def selfcomp_mummer_chunk(self) -> int:
        return self._selfcomp_mummer_chunk

    @property
    def synteny(self) -> str:
        return self._synteny

    @property
    def intron_size(self) -> str:
        return self._intron_size

    @property
    def busco_lineages_path(self) -> str:
        return self._busco_lineages_path

    @property
    def busco_lineage(self) -> str:
        return self._busco_lineage

    @property
    def microfinder_threshold(self) -> int:
        return self._microfinder_threshold

    @property
    def multi_mapping(self) -> str:
        return self._multi_mapping

    @property
    def all_output(self) -> bool:
        return self._all_output

    @property
    def outdir(self) -> str:
        return self._outdir

    @property
    def input_fasta_idx(self) -> str:
        return self._input_fasta_idx

    @property
    def alignment_bin(self) -> str:
        return self._alignment_bin

    @property
    def agp(self) -> str:
        return self._agp

    def __init__(
        self,
        assembly_fasta: str,
        cram: List[str],
        reads: List[str],
        read_type: str,
        teloseq: str,
        aligner: str,
        map_order: str,
        tolid: str,
        assem_level: str,
        assem_version: str,
        latin_name: str,
        defined_class: str,
        project_id: str,
        kmer_length: int,
        kmer_profile: str,
        alignment_genesets: List[str],
        selfcomp_motif_len: int,
        selfcomp_mummer_chunk: int,
        synteny: List[str],
        intron_size: str,
        busco_lineages_path: str,
        busco_lineage: str,
        microfinder_threshold: int
    ):
        self._assembly_fasta = assembly_fasta
        self._cram = cram
        self._reads = reads
        self._read_type = read_type
        self._telo_motif = teloseq
        self._aligner = aligner
        self._map_order = map_order
        self._tolid = tolid

        self._assem_level = assem_level
        self._assem_version = assem_version
        self._latin_name = latin_name
        self._defined_class = defined_class
        self._project_id = project_id
        self._kmer_length = kmer_length
        self._project_id = kmer_profile
        self._alignment_genesets = alignment_genesets
        self._selfcomp_motif_len = selfcomp_motif_len
        self._selfcomp_mummer_chunk = selfcomp_mummer_chunk
        self._synteny = synteny
        self._intron_size = intron_size
        self._busco_lineages_path = busco_lineages_path
        self._busco_lineage = busco_lineage
        self._microfinder_threshold = microfinder_threshold

        self._sample = ""
        self._multi_mapping = ""
        self._all_output = ""
        self._outdir = ""
        self._input_fasta_idx = ""
        self._alignment_bin = ""
        self._agp = ""

    def update_with_hic_build_params(
        self,
        assembly_fasta: str,
        input_files: List[str],
        read_type: str,
        sample: str,
        teloseq: str,
        aligner: str,
        map_order: str,
        multi_mapping: str,
        all_output: str,
        input_fasta_idx: str,
        alignment_bin: str,
        agp: str
    ):
        cram = []
        reads = []
        for input_file in input_files:
            if input_file.endswith(".cram"):
                cram.append(input_file)
            elif input_file.endswith(".fasta.gz"):
                reads.append(input_file)

        # Always override.
        self._assembly_fasta = assembly_fasta
        self._multi_mapping = multi_mapping
        self._all_output = all_output
        self._alignment_bin = alignment_bin
        self._input_fasta_idx = input_fasta_idx
        self._agp = agp
        self._sample = sample or self._sample

        # Replace if exists
        self._cram = cram or self._cram
        self._reads = reads or self._reads
        self._read_type = read_type or self._read_type
        self._telo_motif = teloseq or self._telo_motif
        self._alignment_bin = alignment_bin or self._alignment_bin



        self._aligner = self._aligner or aligner
        self._map_order = self._map_order or map_order




        # self._cram = cram or self._cram
        # self._reads = reads or self._reads
        # self._read_type = read_type or self._read_type
        # self._sample = sample or self._sample
        # self._telo_motif = teloseq or self._telo_motif
        # self._aligner = aligner or self._aligner
        # self._map_order = map_order or self._map_order
        # self._multi_mapping = multi_mapping or self._multi_mapping
        # self._all_output = all_output or self._all_output
        # self._input_fasta_idx = input_fasta_idx or self._input_fasta_idx
        # self._alignment_bin = alignment_bin or self._alignment_bin
        # self._agp = agp or self._agp



    # def generate_treeval_input_yaml(self):
    #     return self.treeval_yaml_dict()
