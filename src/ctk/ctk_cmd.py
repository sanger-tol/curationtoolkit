from ctk.assembly import Assembly
from ctk.hicbuild import hic_build
from ctk.jiraclient import JiraClient
from ctk.farm_data import ToLDataParser

import click
from requests.exceptions import HTTPError

import sys
import re
import os


def confirm_jira_ticket_format(ctx, param, value):
    if re.match("^(RC|GRIT)-[0-9]+$", value):
        return value
    else:
        raise click.BadParameter("JIRA ticket key invalid.")


def cli():
    try:
        ctk_main()
    except (HTTPError, ValueError) as err:
        sys.exit(f"{err.__class__.__name__}: {err}")


@click.group()
@click.argument("jira_ticket_id", type=str, callback=confirm_jira_ticket_format)
@click.pass_context
def ctk_main(ctx, jira_ticket_id):
    """Main function for command-line interface."""

    # Initialize access to Jira API.
    jira_issue = JiraClient(
        jira_url=os.getenv("JIRA_URL"), jira_api_key=os.getenv("JIRA_TOKEN")
    )

    # Using JIRA ticket id retrieve path to yaml from previous run.
    assembly_yaml_path = jira_issue.get_treeval_yaml_path_from_issue_key(jira_ticket_id)
    treeval_run_id = jira_issue.get_treeval_run_ids_from_issue_key(jira_ticket_id)
    treeval_yaml_path = os.path.join(
        os.path.dirname(os.path.dirname(assembly_yaml_path)),
        "treeval",
        treeval_run_id,
        f"{treeval_run_id}.yaml",
    )

    # Read data from yaml using treeval run path.
    farm_data = ToLDataParser()
    (
        tv_yaml_input_fasta,
        tv_yaml_cram,
        tv_yaml_reads,
        tv_yaml_read_type,
        tv_yaml_teloseq,
        tv_yaml_aligner,
        tv_yaml_map_order,
    ) = farm_data.get_treeval_yaml_data(treeval_yaml_path)

    # Use data from previous treeval run yaml to populate assembly.
    assembly = Assembly(
        tv_yaml_input_fasta,
        tv_yaml_cram,
        tv_yaml_reads,
        tv_yaml_read_type,
        tv_yaml_teloseq,
        tv_yaml_aligner,
        tv_yaml_map_order,
    )

    ctx.obj = assembly


# Add commands
ctk_main.add_command(hic_build, name="hic-build")



