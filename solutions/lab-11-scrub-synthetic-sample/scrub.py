"""Lab 11 starter: turn a synthetic support log into scrubbed candidate test cases (offline).

A log row is a dict: id, text, customer (a full name), consent (True or False) and date (ISO text).

scrub(text, name)     return the text with: every e-mail address (word characters, @, word characters, a dot and more
                      word characters) replaced by [EMAIL]; every phone number (three digits, three digits, four
                      digits, separated by - or . or a space) by [PHONE]; every order number B- followed by four or
                      more digits by [ORDER]; the customer's full name, and its first name alone, by [NAME]
leftover(text)        True when the text still contains an e-mail, a phone number or an order number of the forms above
candidates(log, today, max_age_days)   a list of {"id", "text"} with the scrubbed text, for rows where consent is True,
                      the row is at most max_age_days old (today is an ISO date text, age = today - date in days),
                      and whose scrubbed text was not produced by an earlier row. Keep the log order.
"""

import re
from datetime import date

EMAIL = r"\w[\w.]*@\w+\.\w+"
PHONE = r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b"
ORDER = r"\bB-\d{4,}\b"


def scrub(text, name):
    out = re.sub(EMAIL, "[EMAIL]", text)
    out = re.sub(PHONE, "[PHONE]", out)
    out = re.sub(ORDER, "[ORDER]", out)
    for part in (name, name.split()[0]):
        out = out.replace(part, "[NAME]")
    return out


def leftover(text):
    return any(re.search(p, text) for p in (EMAIL, PHONE, ORDER))


def candidates(log, today, max_age_days):
    out, seen = [], set()
    for row in log:
        age = (date.fromisoformat(today) - date.fromisoformat(row["date"])).days
        if not row["consent"] or age > max_age_days:
            continue
        clean = scrub(row["text"], row["customer"])
        if clean in seen:
            continue
        seen.add(clean)
        out.append({"id": row["id"], "text": clean})
    return out
