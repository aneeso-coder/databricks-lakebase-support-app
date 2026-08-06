from pathlib import Path
from src.database import run_query, run_write

def seed_database():

    result = run_query(
        "SELECT COUNT(*) AS count FROM tickets"
    )

    if result[0]["count"] > 0:
        return

    seed_file = Path("sql/seed.sql")

    sql = seed_file.read_text()

    run_write(sql)