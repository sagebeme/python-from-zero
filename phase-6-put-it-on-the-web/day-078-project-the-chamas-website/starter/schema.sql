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

-- Every payment we asked M-Pesa for, and what became of it.
--   waiting   M-Pesa hasn't told us yet
--   paid      the money came, and it's in payments
--   failed    cancelled, no money, no answer: nothing was paid
--   check     something is odd: a person must look
CREATE TABLE IF NOT EXISTS mpesa_requests (
    checkout_id TEXT PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES members(id),
    amount INTEGER NOT NULL CHECK (amount > 0),
    status TEXT NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting', 'paid', 'failed', 'check')),
    receipt TEXT
);

-- Wrong tries to log in: when (seconds, from time.time()), and for which phone number.
CREATE TABLE IF NOT EXISTS wrong_logins (
    phone TEXT NOT NULL,
    at REAL NOT NULL
);
