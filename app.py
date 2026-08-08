from flask import Flask, render_template, request, redirect, url_for, abort
from src.schema import create_schema
from src.seed import seed_database
from src.tickets import get_all_tickets, get_ticket_by_id, create_ticket, update_ticket_status
from src.messages import get_messages_for_ticket, add_message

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


@app.route("/tickets/<int:ticket_id>")
def ticket_detail(ticket_id):
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    messages = get_messages_for_ticket(ticket_id)
    return render_template(
        "ticket_detail.html",
        ticket=ticket,
        messages=messages,
    )


@app.route("/tickets/<int:ticket_id>/messages", methods=["POST"])
def add_message_route(ticket_id):
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    message_text = request.form.get("message_text", "")

    try:
        add_message(
            ticket_id=ticket_id,
            message_text=message_text,
            author=_current_user_email(),
        )
    except ValueError as error:
        messages = get_messages_for_ticket(ticket_id)
        return render_template(
            "ticket_detail.html",
            ticket=ticket,
            messages=messages,
            error=str(error),
            message_text=message_text,
        )

    return redirect(url_for("ticket_detail", ticket_id=ticket_id))


@app.route("/tickets/<int:ticket_id>/status", methods=["POST"])
def update_status_route(ticket_id):
    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    status = request.form.get("status", "")

    try:
        update_ticket_status(ticket_id=ticket_id, status=status)
    except ValueError:
        pass

    return redirect(url_for("ticket_detail", ticket_id=ticket_id))


if __name__ == "__main__":
    port = int(
        os.environ.get("PORT", 8000)
    )
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
