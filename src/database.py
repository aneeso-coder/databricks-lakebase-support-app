"""
Lakebase connection helper.

Retrieves the Lakebase PostgreSQL connection URL securely
from Databricks Secrets and provides database utilities.
"""

import base64
import os
from contextlib import contextmanager

import psycopg2
from databricks.sdk import WorkspaceClient
from psycopg2.extras import RealDictCursor
from sqlalchemy import create_engine


workspace_client = WorkspaceClient()


SECRET_SCOPE = os.environ.get(
    "LAKEBASE_SECRET_SCOPE",
    "database"
)

SECRET_KEY = os.environ.get(
    "LAKEBASE_SECRET_KEY",
    "lakebase-url"
)


def get_lakebase_url() -> str:
    """
    Retrieve Lakebase connection URL from Databricks secrets.
    """

    secret = workspace_client.secrets.get_secret(
        scope=SECRET_SCOPE,
        key=SECRET_KEY
    )

    return base64.b64decode(
        secret.value
    ).decode("utf-8")



@contextmanager
def get_connection():
    """
    Create a Lakebase PostgreSQL connection.
    """

    connection = psycopg2.connect(
        get_lakebase_url(),
        cursor_factory=RealDictCursor
    )

    try:
        yield connection

    finally:
        connection.close()



def get_engine():
    """
    Create SQLAlchemy engine.
    """

    return create_engine(
        get_lakebase_url()
    )



def run_query(
    sql: str,
    params=None
):
    """
    Execute SELECT queries.
    """

    with get_connection() as conn:

        with conn.cursor() as cursor:

            cursor.execute(
                sql,
                params
            )

            return cursor.fetchall()



def run_write(
    sql: str,
    params=None
):
    """
    Execute INSERT, UPDATE, DELETE queries.
    """

    with get_connection() as conn:

        with conn.cursor() as cursor:

            cursor.execute(
                sql,
                params
            )

            conn.commit()

            return cursor.rowcount