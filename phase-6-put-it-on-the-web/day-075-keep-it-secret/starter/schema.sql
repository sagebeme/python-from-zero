-- The tables of Umoja's book, as in Phase 5.

CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES members(id),
    paid_on TEXT NOT NULL,
    amount INTEGER NOT NULL CHECK (amount > 0),
    kind TEXT NOT NULL,
    code TEXT UNIQUE
);

-- Who may log in, and what they are. Never the password, only its hash.
CREATE TABLE IF NOT EXISTS logins (
    member_id INTEGER PRIMARY KEY REFERENCES members(id),
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('member', 'treasurer'))
);
