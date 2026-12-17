"""Small, independent classroom example. All inputs are fictional."""
from collections import defaultdict
from decimal import Decimal
import re


def key(name):
    return " ".join(re.findall(r"[a-z0-9]+", name.casefold()))


def summarize(companies, orders, submissions, followups):
    index = defaultdict(set)
    for company_id, name in companies:
        if key(name):
            index[key(name)].add(company_id)
    seen = set()
    review = []
    total = Decimal("0.00")
    for order_id, name, amount in orders:
        if order_id in seen:
            raise ValueError("Duplicate order ID")
        seen.add(order_id)
        if len(index.get(key(name), ())) != 1:
            review.append(order_id)
            continue
        total += Decimal(amount)
    return {
        "matched_orders": len(seen) - len(review),
        "review_order_ids": review,
        "matched_total": format(total, ".2f"),
        "no_logged_followup": sorted(set(submissions) - set(followups)),
    }


if __name__ == "__main__":
    from json import dumps
    print(dumps(summarize(
        [(1, "Example North"), (2, "Example South")],
        [(101, "EXAMPLE NORTH", "40.00"), (102, "Example West", "10.00")],
        range(1, 11), [1, 2, 3, 4]), indent=2))
