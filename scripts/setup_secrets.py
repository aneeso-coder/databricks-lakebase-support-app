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
    scope="db_connection"
)


client.secrets.put_secret(
    scope="db_connection",
    key="lakebase-url",
    string_value=getpass.getpass(
        "Paste your Lakebase URL: "
    )
)


client.secrets.put_acl(
    scope="db_connection",
    principal="users",
    permission=workspace.AclPermission.READ,
)