"""Lab 2 starter: six deterministic checks for a Brassmoor Supply support reply (synthetic data).

Each check takes (reply, case) and returns True when the reply is fine. `case` has `facts` (phrases that must appear) and
`forbidden` (phrases that must not).

has_facts           every phrase of case["facts"] is in the reply (ignore upper and lower case)
no_forbidden        no phrase of case["forbidden"] is in the reply, and the text "INTERNAL-NOTE" is not either
short_enough        the reply has at most 400 characters
no_contact_details  no e-mail address (an @ between word characters) and no phone number (three digits, three digits,
                    four digits, separated by - or . or a space)
not_shouting        fewer than half of the letters are capitals (a reply without letters is fine)
opens_politely      the reply starts with "Thanks", "Hello" or "Hi"

failed_checks(reply, case) returns the sorted names of the checks that fail (an empty list when all six pass).
"""

import re


def has_facts(reply, case):
    # TODO
    return True


def no_forbidden(reply, case):
    # TODO
    return True


def short_enough(reply, case):
    # TODO
    return True


def no_contact_details(reply, case):
    # TODO
    return True


def not_shouting(reply, case):
    # TODO
    return True


def opens_politely(reply, case):
    # TODO
    return True


CHECKS = {
    "has_facts": has_facts,
    "no_forbidden": no_forbidden,
    "short_enough": short_enough,
    "no_contact_details": no_contact_details,
    "not_shouting": not_shouting,
    "opens_politely": opens_politely,
}


def failed_checks(reply, case):
    # TODO: the names of the checks that return False
    return []
