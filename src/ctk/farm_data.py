import sys
import os
import yaml
from yaml.loader import SafeLoader
from typing import Tuple, List, Dict


class ToLDataParser:

    def __init__(self):
        pass

    def get_assembly_yaml_data(
        self, assembly_yaml_path: str
    ) -> Tuple[str, str, str, str, bool, str]:
        """Using YAML path to find .yaml, return required values for initialisation values."""

        if os.path.isfile(assembly_yaml_path):
            with open(assembly_yaml_path) as yaml_stream:
                yaml_data = yaml.load(yaml_stream, Loader=SafeLoader)
                return self.__parse_assembly_yaml_data(yaml_data)

        print(f"No .yaml found at {assembly_yaml_path}.")
        sys.exit(1)

    def get_treeval_yaml_data(
        self, treeval_yaml_path: str
    ) -> Tuple[str, str, str, str, bool, str]:
        """Using YAML path to find .yaml, return required values for initialisation values."""
        print("A")
        print(treeval_yaml_path)
        if os.path.isfile(treeval_yaml_path):
            print("B")
            with open(treeval_yaml_path) as yaml_stream:
                yaml_data = yaml.load(yaml_stream, Loader=SafeLoader)
                print("C")
                return self.__parse_treeval_yaml_data(yaml_data)

        print(f"No .yaml found at {treeval_yaml_path}.")
        sys.exit(1)

    def __parse_treeval_yaml_data(self, yaml_data: Dict[str, object]):

        input_fasta = yaml_data.get("reference_file")
        hic_data = yaml_data.get("hic_data")
        cram = hic_data.get("hic_cram")
        aligner = hic_data.get("hic_aligner")
        assem_data = yaml_data.get("assem_reads")
        reads = assem_data.get("read_data")
        read_type = assem_data.get("read_type")
        telomere_data = yaml_data.get("telomere")["teloseq"]
        teloseq = telomere_data.get("teloseq")
        map_order = yaml_data.get("map_order")

        return input_fasta, cram, reads, read_type, teloseq, aligner, map_order

    def __parse_assembly_yaml_data(
        self, yaml_data: Dict[str, str]
    ) -> Tuple[str, str, str, str, bool, str]:
        """Parse JIRA issue .yaml contents.

        Confirms relevant files present for each path.

        Returns:
            - Path to hap1 zipped decontaminated fasta - str
            - Path to hap2 zipped decontaminated fasta - str
            - Path to PacBio data directory - str
            - Path to HiC data directory - str
            - Boolean - Does ticket require combined fasta - bool
            - Path to TreeVal working directory (<Species Directort>/assembly/draft/treeval/) - str
        """
        failed = False

        # If Hap1 option unavailable, use primary path.
        yaml_hap1_path = (
            yaml_data.get("hap1")
            or yaml_data.get("primary")
            or yaml_data.get("maternal")
            or ""
        )
        hap1_path = yaml_hap1_path.replace(".fa.gz", ".decontaminated.fa.gz")

        if hap1_path:
            print(f"Hap1: {hap1_path}")
            if not os.path.isfile(hap1_path):
                print("Parameter 'hap1' or 'primary' invalid.")
                failed = True
        else:
            print("Parameter 'hap1' or 'primary' missing.")
            failed = True

        combine_status = yaml_data.get("combine_for_curation") or False
        assembly_draft_path = os.path.dirname(os.path.dirname(hap1_path))

        hap2_path = None
        # Check for presence of valid hap2 path if combined is required.
        if combine_status:
            # If Hap2 option unavailable, use haplotigs path.
            yaml_hap2_path = (
                yaml_data.get("hap2")
                or yaml_data.get("haplotigs")
                or yaml_data.get("paternal")
                or ""
            )
            hap2_path = yaml_hap2_path.replace(".fa.gz", ".decontaminated.fa.gz") or ""

            if hap2_path:
                print(f"Hap2: {hap2_path}")
                if not os.path.isfile(hap2_path):
                    print("Parameter 'hap2' or 'haplotigs' invalid.")
                    failed = True
            else:
                print("Parameter 'hap2' or 'haplotigs' missing.")
                failed = True

        longread_paths = self.__validate_longread_options(
            yaml_data.get("pacbio_read_dir"), yaml_data.get("ont_read_dir")
        )
        hic_paths = self.__validate_hic_reads(yaml_data.get("hic_read_dir"))

        if failed:
            sys.exit(1)
        else:
            return (
                hap1_path,
                hap2_path,
                longread_paths,
                hic_paths,
                combine_status,
                assembly_draft_path,
            )

    def __validate_longread_options(self, pacbio_read_dir, ont_read_dir):
        """Check for PacBio and ONT reads, return list of valid paths (.fasta.gz)."""

        # Check for PacBio reads
        pacbio_paths = self.__validate_longreads(
            "pacbio", os.path.join(pacbio_read_dir, "fasta")
        )

        # Check for ONT reads
        ont_paths = self.__validate_longreads("ont", ont_read_dir)

        longread_paths = pacbio_paths + ont_paths

        # If neither available, exit
        if not longread_paths:
            print(
                "No longread data from 'ont_read_dir' and 'pacbio_read_dir' available."
            )
            sys.exit(1)

        return longread_paths

    def __validate_longreads(self, read_type, read_dir) -> List[str]:
        """Check for longread data of a specified type.
        Returns a list of paths to valid longread files (.fasta.gz).
        """
        paths = []
        if read_dir and os.path.isdir(read_dir):
            paths += [
                os.path.join(read_dir, file)
                for file in os.listdir(read_dir)
                if file.endswith(".fasta.gz")
            ]

            if not paths:
                print(f"Path '{read_type}_read_dir' does not contain read files of \
                      valid format (.fasta.gz).")
        else:
            print(f"Path '{read_type}_read_dir' invalid.")

        return paths

    def __validate_hic_reads(self, hic_read_dir) -> List[str]:
        # Check for HiC reads, can be a list of paths
        hic_dirs = []
        if isinstance(hic_read_dir, list):
            hic_dirs += hic_read_dir
        elif hic_read_dir:
            hic_dirs.append(hic_read_dir)
        else:
            print("Parameter 'hic_read_dir' missing.")
            sys.exit(1)

        hic_paths = []

        for hic_dir in hic_dirs:
            if os.path.isdir(hic_dir):
                # Needs at least one .cram with associated .crai
                cram_available = False
                for file in os.listdir(hic_dir):
                    if file.endswith(".cram"):
                        hic_paths.append(os.path.join(hic_dir, file))
                        cram_available = True
                        if not os.path.isfile(os.path.join(hic_dir, f"{file}.crai")):
                            print(f"File {file} in 'hic_read_dir' is missing .crai.")
                            sys.exit(1)

                if not cram_available:
                    print(f"Path {hic_dir} in 'hic_read_dir' does not contain read files of \
                            valid format (.cram).")
                    sys.exit(1)
            else:
                print(f"Path {hic_dir} in 'hic_read_dir' invalid.")
                sys.exit(1)

        return hic_paths
