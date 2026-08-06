from flask import Flask, render_template
from src.schema import create_schema
from src.seed import seed_database

import os

app = Flask(__name__)
create_schema()
seed_database()

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    port = int(
        os.environ.get("PORT", 8000)
    )
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )