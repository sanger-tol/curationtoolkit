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

    def treeval_yaml_dict(self) -> Dict[str, any]:
        return {
            "assembly": {
                "assem_level": "scaffold",
                "assem_version": 1,
                "sample_id": "ilEctDece2",
                "latin_name": "to_provide_taxonomic_rank",
                "defined_class": "insects",
                "project_id": "DTOL",
            },
            "reference_file": self.assembly_fasta,
            "map_order": self.map_order,
            "assem_reads": {"read_type": self.read_type, "read_data": self.reads},
            "kmer_profile": {
                "kmer_length": 31,
                "profile": "/lustre/scratch122/tol/resources/busco/latest",
            },
            "hic_data": {"hic_cram": self.cram, "hic_aligner": self.aligner},
            "alignment": {"genesets": []},
            "self_comp": {"motif_len": 0, "mummer_chunk": 20},
            "synteny": [],
            "outdir": "NEEDS TESTING",
            "intron": {"size": "50k"},
            "telomere": {"teloseq": self._telo_motif},
            "busco": {
                "lineages_path": "/lustre/scratch122/tol/resources/busco/latest",
                "lineage": "lepidoptera_odb10",
            },
            "microfinder": {"threshold": 5000000},
        }

    def __init__(
        self,
        assembly_fasta: str,
        cram: List[str],
        reads: List[str],
        read_type: str,
        teloseq: str,
        aligner: str,
        map_order: str
    ):

        self._assembly_fasta = assembly_fasta
        self._cram = cram
        self._reads = reads
        self._read_type = read_type
        self._telo_motif = teloseq
        self._aligner = aligner
        self._map_order = map_order

    def update_with_hic_build_params(
        self,
        assembly_fasta: str,
        cram: List[str],
        reads: List[str],
        read_type: str,
        sample: str,
        teloseq: str,
        aligner: str,
        map_order: str,
        multi_mapping: str,
        all_output: str,
        outdir: str,
        input_fasta_idx: str,
        alignment_bin: str,
        agp: str,
    ):
        self._assembly_fasta = assembly_fasta
        self._cram = cram
        self._reads = reads
        self._read_type = read_type
        self._sample = sample
        self._telo_motif = teloseq
        self._aligner = aligner
        self._map_order = map_order
        self._multi_mapping = multi_mapping
        self._all_output = all_output
        self._outdir = outdir
        self._input_fasta_idx = input_fasta_idx
        self._alignment_bin = alignment_bin
        self._agp = agp

    def generate_treeval_input_yaml(self):
        return self.treeval_yaml_dict()
