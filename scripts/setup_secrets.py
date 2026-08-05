"""
Creates Databricks secret scope and stores Lakebase credentials.

Run once during setup.

Never commit secret values.
"""

from databricks.sdk import WorkspaceClient
from databricks.sdk.service import workspace
import getpass


client = WorkspaceClient()


client.secrets.create_scope(
    scope="database"
)


client.secrets.put_secret(
    scope="database",
    key="lakebase-url",
    string_value=getpass.getpass(
        "Paste your Lakebase URL: "
    )
)


client.secrets.put_acl(
    scope="database",
    principal="users",
    permission=workspace.AclPermission.READ,
)