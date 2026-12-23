-- Made-up members and payments, so that a new database has something to show.

INSERT INTO members (id, name, phone) VALUES
    (1, 'Atieno Odhiambo', '0700000101'),
    (2, 'Ouma Okello', '0700000102'),
    (3, 'Njeri Kamau', '0700000103'),
    (4, 'Kevin Mutua', '0700000104'),
    (5, 'Halima Yusuf', '0700000105'),
    (6, 'Achieng Were', '0700000106'),
    (7, 'Baraka Mwangi', '0700000107'),
    (8, 'Wanjiku Njoroge', '0700000108'),
    (9, 'Otieno Ochieng', '0700000109'),
    (10, 'Zawadi Ali', '0700000110'),
    (11, 'Kiptoo Cheruiyot', '0700000111'),
    (12, 'Musa Hassan', '0700000112');

-- An INSERT can take its rows from a SELECT. This one writes a payment for every member.
INSERT INTO payments (member_id, paid_on, amount, kind)
    SELECT id, '2026-10-10', 500, 'contribution' FROM members;

-- Kevin missed the meeting in November, and Musa the one in December.
INSERT INTO payments (member_id, paid_on, amount, kind)
    SELECT id, '2026-11-14', 500, 'contribution' FROM members WHERE id != 4;

INSERT INTO payments (member_id, paid_on, amount, kind)
    SELECT id, '2026-12-12', 500, 'contribution' FROM members WHERE id NOT IN (5, 12);

INSERT INTO payments (member_id, paid_on, amount, kind, code) VALUES
    (5, '2026-12-12', 500, 'contribution', 'TLC4K7QX2M'),
    (4, '2026-12-12', 50, 'fine', NULL);
