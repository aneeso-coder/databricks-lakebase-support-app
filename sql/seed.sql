INSERT INTO tickets (title, status, created_by)
VALUES
('Laptop not booting', 'open', 'John'),
('VPN connection issue', 'in_progress', 'Sarah'),
('Email access problem', 'resolved', 'Michael');

INSERT INTO ticket_messages (ticket_id, message_text, author)
VALUES
(1, 'Laptop displays a black screen.', 'John'),
(1, 'Please try holding the power button for 10 seconds.', 'Support'),

(2, 'VPN disconnects after a few minutes.', 'Sarah'),
(2, 'Our network team is investigating.', 'Support'),

(3, 'Unable to access Outlook this morning.', 'Michael'),
(3, 'Issue resolved after mailbox sync.', 'Support');