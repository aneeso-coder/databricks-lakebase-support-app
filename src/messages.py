"""
Ticket message data access.

Read and write rows in the ticket_messages table, built on the
run_query / run_write utilities in src.database.
"""

from src.database import run_query, run_write

def get_messages_for_ticket(ticket_id):
    """
    Return all messages for a ticket, oldest first.
    """

    return run_query(
        """
        SELECT
            message_id,
            ticket_id,
            message_text,
            author,
            created_at
        FROM ticket_messages
        WHERE ticket_id = %s
        ORDER BY created_at ASC
        """,
        (ticket_id,)
    )

def add_message(ticket_id, message_text, author):
    """
    Insert a new message on a ticket.

    Returns the number of rows inserted.
    Raises ValueError on invalid input.
    """

    message_text = (message_text or "").strip()
    author = (author or "").strip()

    if not message_text:
        raise ValueError("message_text is required")

    if not author:
        raise ValueError("author is required")

    return run_write(
        """
        INSERT INTO ticket_messages (ticket_id, message_text, author)
        VALUES (%s, %s, %s)
        """,
        (ticket_id, message_text, author)
    )