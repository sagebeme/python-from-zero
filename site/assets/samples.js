// The seven small programs on the home page, and what they print.
window.SAMPLES = [
 {
  "says": "You can add up a meeting.",
  "code": "members = 12\npaid = 11\n\nprint(f\"Collected: KES {paid * 500:,}\")\nprint(f\"Still to come: {members - paid}\")",
  "out": "Collected: KES 5,500\nStill to come: 1"
 },
 {
  "says": "You can keep the members' book, and put it in order.",
  "code": "members = [\n    {\"name\": \"Kevin\", \"savings\": 4000},\n    {\"name\": \"Halima\", \"savings\": 9500},\n    {\"name\": \"Njeri\", \"savings\": 7000},\n]\n\nfor member in sorted(members, key=lambda m: m[\"savings\"], reverse=True):\n    print(f\"{member['name']:<8} {member['savings']:>6,}\")",
  "out": "Halima    9,500\nNjeri     7,000\nKevin     4,000"
 },
 {
  "says": "You can read a payment message, instead of typing it over.",
  "code": "import re\n\nmessage = \"TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF\"\nfound = re.search(r\"^(\\w+) Confirmed.*?Ksh([\\d,]+)\\.00 from (.+)$\", message)\n\ncode, amount, name = found.groups()\nprint(f\"{name.title()} paid {amount} shillings. Code: {code}\")",
  "out": "Halima Yusuf paid 500 shillings. Code: TLC4K7QX2M"
 },
 {
  "says": "You can prove that a rule holds.",
  "code": "def loan_limit(savings):\n    \"\"\"A member may borrow three times their savings.\"\"\"\n    return savings * 3\n\n\ndef test_loan_limit():\n    assert loan_limit(3000) == 9000\n\n\ndef test_no_savings_no_loan():\n    assert loan_limit(0) == 0",
  "out": "2 passed in 0.01s"
 },
 {
  "says": "You can ask a database, and nothing gets lost.",
  "code": "import sqlite3\n\ndb = sqlite3.connect(\":memory:\")\ndb.execute(\"CREATE TABLE payments (name TEXT, amount INTEGER)\")\ndb.executemany(\"INSERT INTO payments VALUES (?, ?)\",\n               [(\"Halima\", 500), (\"Kevin\", 550), (\"Halima\", 500)])\n\nfor name, total in db.execute(\n        \"SELECT name, SUM(amount) FROM payments GROUP BY name\"):\n    print(name, total)",
  "out": "Halima 1000\nKevin 550"
 },
 {
  "says": "You can put it on a website. This is one page's code, and what it answers.",
  "code": "from fastapi import FastAPI\n\napp = FastAPI()\nsavings = {\"halima\": 9500, \"kevin\": 4000}\n\n\n@app.get(\"/savings/{name}\")\ndef show_savings(name: str):\n    return {\"name\": name, \"savings\": savings[name]}",
  "out": "GET /savings/halima\n\n{\"name\":\"halima\",\"savings\":9500}"
 },
 {
  "says": "You can let members ask in their own words. The rule and the sum come from your code, not from the AI. Shortened from the final project.",
  "code": "question = \"Can I borrow 9,000?\"\n\nrules = find_rules(question)\nanswer = assistant.ask(question, rules, member=\"Halima\")\n\nprint(answer.text)\nprint(\"Source:\", answer.source)",
  "out": "Yes. You've saved 9,500 shillings, and you may\nborrow up to three times that.\nSource: Rule 5, Loans"
 }
];
