from jira import JIRA
import sys


class JiraClient:

    def __init__(
        self,
        jira_url: str,
        jira_api_key: str,
    ) -> None:

        print(f"Attempting connection to jira server: {jira_url}")
        print(f"Token: {jira_api_key}")

        self.jira = JIRA(server=jira_url, token_auth=(jira_api_key))
        print("Connection successful")

    def get_treeval_yaml_path_from_issue_key(self, jira_key: str) -> str:

        data = self.jira.issue(jira_key)

        return data.fields.customfield_13408

    def get_treeval_run_ids_from_issue_key(self, jira_key: str) -> str:
        """Parse 'Treeval' string to retrieve the names (<tolid>_<assembly>) of each assembly
        required for ticket.
        """
        data = self.jira.issue(jira_key)

        if data.fields.customfield_12200:
            for treeval_run in data.fields.customfield_12200.split(", "):
                if treeval_run.startswith("hap1:"):
                    return treeval_run.replace("hap1: ", "")
                elif treeval_run.startswith("merged:"):
                    return treeval_run.replace("merged: ", "")
                elif treeval_run.startswith("hap2:"):
                    return treeval_run.replace("hap2: ", "")

        print("No treeval runs found.")
        sys.exit(1)
