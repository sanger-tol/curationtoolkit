from ctk.assembly import Assembly
from ctk import hicmap_options

import click
from typing import Dict
import os
import time
import yaml
import sys
from enum import Enum


@click.command()
@click.pass_context
@hicmap_options.input_fasta
@hicmap_options.input_files
@hicmap_options.read_type
@hicmap_options.sample
@hicmap_options.teloseq
@hicmap_options.aligner
@hicmap_options.map_order
@hicmap_options.multi_mapping
@hicmap_options.all_output
@hicmap_options.outdir
@hicmap_options.input_fasta_idx
@hicmap_options.alignment_bin
@hicmap_options.agp
def hic_build(
    ctx,
    input_fasta,
    input_files,
    read_type,
    sample,
    teloseq,
    aligner,
    map_order,
    multi_mapping,
    all_output,
    outdir,
    input_fasta_idx,
    alignment_bin,
    agp,
):
    run_assembly = ctx.obj

    if outdir and os.path.isdir(outdir):
        working_dir=outdir
    else:
        working_dir=os.getcwd()


    # Request agp when bin is available.


    # If agp provided, warn bin is unavailable.



    # SELECT TWO CHOICES

    #self._aligner = aligner or self._aligner
    #self._map_order = map_order or self._map_order

    
    # Apply provided params to assembly.
    run_assembly.update_with_hic_build_params(
        input_fasta,
        input_files,
        read_type,
        sample,
        teloseq,
        aligner,
        map_order,
        multi_mapping,
        all_output,
        input_fasta_idx,
        alignment_bin,
        agp
    ) 


    hicbuild = HicBuilder()
    selected_workflow = hicbuild.select_workflow(
        assem=run_assembly, run_pretext=True, run_higlass=False
    )
    hicbuild.check_inputs(
        assem=run_assembly, working_dir=working_dir, selected_workflow=selected_workflow
    )

    build_result = hicbuild.build(
        assem=run_assembly, working_dir=working_dir, selected_workflow=selected_workflow
    )
    print(build_result)


class HicWorkflow(Enum):
    TREEVAL = 1
    CURATION_PRETEXT = 2
    ZIPPY_PRETEXT = 3


class HicBuilder:

    def __init__(self):
        pass

    def select_workflow(self, assem: Assembly, run_pretext, run_higlass):

        if run_pretext:
            if assem.alignment_bin:
                return HicWorkflow.ZIPPY_PRETEXT
            else:
                return HicWorkflow.CURATION_PRETEXT

        if run_higlass:
            return HicWorkflow.TREEVAL

    def check_inputs(
        self, assem: Assembly, working_dir, selected_workflow: HicWorkflow
    ):
        click.echo("=============================================================")
        click.echo(" --------------------- PARAMETER REVIEW ---------------------")
        click.echo("=============================================================")
        click.echo("   Parameters loaded from: ")
        match selected_workflow:
            case HicWorkflow.TREEVAL:
                click.echo("   For launching: sanger-tol/treeval")
            case HicWorkflow.CURATION_PRETEXT:
                click.echo("   For launching: sanger-tol/curationpretext")
            case HicWorkflow.ZIPPY_PRETEXT:
                click.echo("   For launching: sanger-tol/zippypretext")
        click.echo("")
        click.echo("=============================================================")
        click.echo(" INPUT FILES")
        click.echo("=============================================================")
        click.echo(f"   Assembly fasta: {assem.assembly_fasta}")

        if selected_workflow == HicWorkflow.ZIPPY_PRETEXT:
            click.echo(f"   input_fasta_idx: {assem.input_fasta_idx}")
            click.echo(f"   Bin alignment file: {assem.bin}")
            click.echo(f"   AGP file: {assem.agp}")
        else:
            click.echo("")
            click.echo("   Reads:")
            for read in assem.reads:
                click.echo(f"    - {read}")

            click.echo("")
            click.echo("   Crams:")
            for cram_file in assem.cram:
                click.echo(f"    - {cram_file}")
        click.echo("")
        click.echo("=============================================================")
        click.echo(" OPTIONS")
        click.echo("=============================================================")
        click.echo(f"   Read Type:     {assem.read_type}")
        click.echo(f"   Sample:        {assem.sample}")
        click.echo(f"   Telo motif:    {assem.telo_motif}")
        click.echo(f"   HiC aligner:   {assem.aligner}")
        click.echo(f"   Map order:     {assem.map_order}")
        click.echo(f"   Multi-mapping: {assem.multi_mapping}")
        click.echo(f"   all_output:    {assem.all_output}")
        click.echo("")
        click.echo("=============================================================")
        click.echo(" OUTPUT DIRECTORY:")
        click.echo("=============================================================")
        click.echo(f"   {working_dir}")
        click.echo("")
        click.echo("=============================================================")
        click.echo("")
        click.confirm("Launch with these parameters?", abort=True)

    def build(self, assem: Assembly, working_dir: str, selected_workflow: HicWorkflow):
        if selected_workflow == HicWorkflow.TREEVAL:
            return self.__run_treeval(assem, working_dir)
        elif selected_workflow == HicWorkflow.CURATION_PRETEXT:
            return self.__run_curationpretext(assem, working_dir)
        elif selected_workflow == HicWorkflow.ZIPPY_PRETEXT:
            return self.__run_zippypretext(assem, working_dir)
        else:
            print("No workflow select.")
            sys.exit(1)

    def __run_curationpretext(self, assem: Assembly, working_dir: str):

        # Set up working directory
        output_dir, run_dir = self.__set_up_working_directory(working_dir, assem.tolid)

        # Build nf_args
        nf_args = f"--cram {assem.input_fasta_idx} --reads {assem.reads} --read_type {assem.read_type} --teloseq {assem.telo_motif} --aligner {assem.aligner} --map_order {assem.map_order} --multi_mapping {assem.multi_mapping} --all_output {assem.all_output}"

        # Build command
        nf_cmd = self.__build_nf_command(
            os.getenv("WORKFLOW_NF_TREEVAL"), assem.assembly_fasta, output_dir, nf_args
        )

        command = self.__build_farm_command(
            cmd_error=os.path.join(run_dir, f"{assem.tolid}.e"),
            cmd_log=os.path.join(run_dir, f"{assem.tolid}.o"),
            farm_queue="oversubscribed",
            farm_head_memory_mb=2000,
            farm_cores=2,
            cmd=nf_cmd,
        )

        return self.__run_command(command, run_location=run_dir)

    def __run_zippypretext(self, assem: Assembly, working_dir: str):

        # Set up working directory
        output_dir, run_dir = self.__set_up_working_directory(working_dir, assem.tolid)

        # Build nf_args
        nf_args = f"--idxfile {assem.input_fasta_idx} --hicmap {assem.alignment_bin} --agp {assem.agp}"

        # Build command
        nf_cmd = self.__build_nf_command(
            os.getenv("WORKFLOW_NF_ZIPPYPRETEXT"),
            input_file=assem.input_fasta,
            output_dir=output_dir,
            nf_args=nf_args,
        )

        command = self.__build_farm_command(
            cmd_error=os.path.join(run_dir, f"{assem.tolid}.e"),
            cmd_log=os.path.join(run_dir, f"{assem.tolid}.o"),
            farm_queue="oversubscribed",
            farm_head_memory_mb=2000,
            farm_cores=2,
            cmd=nf_cmd,
        )

        return self.__run_command(command, run_location=run_dir)

    def __run_treeval(self, assem: Assembly, working_dir: str):

        # Set up working directory
        output_dir, run_dir = self.__set_up_working_directory(working_dir, assem.tolid)

        # Generate input yaml and store locally.
        yaml_path = os.path.join(run_dir, f"{assem.tolid}.yaml")
        self.__create_treeval_yaml(yaml_path, assem.generate_treeval_input_yaml())

        # Build command
        nf_cmd = self.__build_nf_command(
            os.getenv("WORKFLOW_NF_CURATIONPRETEXT"),
            input_file=yaml_path,
            output_dir=output_dir,
            nf_args="",
        )

        command = self.__build_farm_command(
            cmd_error=os.path.join(run_dir, f"{assem.tolid}.e"),
            cmd_log=os.path.join(run_dir, f"{assem.tolid}.o"),
            farm_queue="oversubscribed",
            farm_head_memory_mb=2000,
            farm_cores=2,
            cmd=nf_cmd,
        )

        return self.__run_command(command=command, run_location=run_dir)

    def __run_command(self, command: str, run_location: str) -> str:
        """Run command as subprocess"""

        print(command)
        # cmd = f"cd {run_location}; {command}"
        # output = subprocess.run(
        #     cmd, shell=True, executable="/usr/local/bin/bash"
        # )

        # if output.stderr:
        #     print(f"Subprocess error: {output.stderr}")

        # # Normal operation writes to the error log, so continue even if error printed.
        # return output.stdout

    def __create_treeval_yaml(
        self, target_path: str, yaml_data: Dict[str, Dict[str, str]]
    ) -> yaml:
        """Save dictionary to .yaml"""
        with open(target_path, "w") as file:
            yaml.safe_dump(yaml_data, file)

    def __set_up_working_directory(self, working_dir_path, tolid):
        time_str = time.strftime("%Y%m%d-%H%M")

        output_path = os.path.join(
            working_dir_path, f"ctk_{tolid}_{time_str}", "output"
        )
        os.makedirs(output_path, exist_ok=True)

        return output_path, os.path.dirname(output_path)

    def __build_nf_command(
        self, nf_main_path: str, input_file: str, output_dir: str, nf_args: str
    ) -> str:

        # Set up environment
        group_command = "sg tolengine -c;"
        module_command = "module load -f nextflow/25.04.6-5954;"

        nf_command = f"nextflow run {nf_main_path} --input {input_file} --outdir {output_dir} -profile sanger,singularity {nf_args}"

        return f"{module_command} {group_command} {nf_command}"

    def __build_farm_command(
        self,
        cmd_error: str,
        cmd_log: str,
        farm_queue: str,
        farm_head_memory_mb: int,
        farm_cores: int,
        cmd: str,
    ) -> str:

        return f"bsub -e {cmd_error} -o {cmd_log} -n {farm_cores} -q {farm_queue} -M{farm_head_memory_mb} -R'select[mem>{farm_head_memory_mb}] rusage[mem={farm_head_memory_mb}] span[hosts=1]' '{cmd}'"
