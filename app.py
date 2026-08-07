from flask import Flask, render_template, request, redirect, url_for
from src.schema import create_schema
from src.seed import seed_database
from src.tickets import get_all_tickets, create_ticket

import os

app = Flask(__name__)
create_schema()
seed_database()


def _current_user_email():
    """
    Email of the logged-in user.

    Databricks Apps inject the X-Forwarded-Email header for the
    authenticated user. Locally that header is absent, so fall back
    to DEV_USER_EMAIL (default "local-dev@example.com").
    """

    return request.headers.get(
        "X-Forwarded-Email",
        os.environ.get("DEV_USER_EMAIL", "local-dev@example.com"),
    )


@app.route("/")
def home():
    tickets = get_all_tickets()
    return render_template("index.html", tickets=tickets)


@app.route("/tickets/create", methods=["GET", "POST"])
def create_ticket_route():
    if request.method == "POST":
        title = request.form.get("title", "")

        try:
            create_ticket(
                title=title,
                created_by=_current_user_email(),
            )
        except ValueError as error:
            return render_template(
                "create_ticket.html",
                error=str(error),
                title=title,
            )

        return redirect(url_for("home"))

    return render_template("create_ticket.html")


if __name__ == "__main__":
    port = int(
        os.environ.get("PORT", 8000)
    )
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
