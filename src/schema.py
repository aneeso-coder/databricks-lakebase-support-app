from pathlib import Path
from src.database import run_write

def create_schema():

    schema_file = Path("sql/schema.sql")

    sql = schema_file.read_text()

    run_write(sql)