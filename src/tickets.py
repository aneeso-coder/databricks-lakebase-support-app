"""
Ticket data access.

CRUD helpers for the tickets table, built on the
run_query / run_write utilities in src.database.
"""

from src.database import run_query, run_write


VALID_STATUSES = ("open", "in_progress", "resolved")


def get_all_tickets():
    """
    Return all tickets, newest first.
    """

    return run_query(
        """
        SELECT
            ticket_id,
            title,
            status,
            created_by,
            created_at
        FROM tickets
        ORDER BY created_at DESC
        """
    )


def get_ticket_by_id(ticket_id):
    """
    Return a single ticket by id, or None if not found.
    """

    result = run_query(
        """
        SELECT
            ticket_id,
            title,
            status,
            created_by,
            created_at
        FROM tickets
        WHERE ticket_id = %s
        """,
        (ticket_id,)
    )

    return result[0] if result else None


def create_ticket(title, created_by, status="open"):
    """
    Insert a new ticket.

    Returns the number of rows inserted.
    Raises ValueError on invalid input.
    """

    title = (title or "").strip()
    created_by = (created_by or "").strip()

    if not title:
        raise ValueError("title is required")

    if not created_by:
        raise ValueError("created_by is required")

    if status not in VALID_STATUSES:
        raise ValueError(
            f"status must be one of {VALID_STATUSES}"
        )

    return run_write(
        """
        INSERT INTO tickets (title, status, created_by)
        VALUES (%s, %s, %s)
        """,
        (title, status, created_by)
    )


def update_ticket_status(ticket_id, status):
    """
    Update a ticket's status.

    Returns the number of rows updated.
    Raises ValueError on invalid status.
    """

    if status not in VALID_STATUSES:
        raise ValueError(
            f"status must be one of {VALID_STATUSES}"
        )

    return run_write(
        """
        UPDATE tickets
        SET status = %s
        WHERE ticket_id = %s
        """,
        (status, ticket_id)
    )