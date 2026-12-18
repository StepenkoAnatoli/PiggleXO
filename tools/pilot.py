"""Apply the ten-qualified-buyer rule to one offer, without contacting anyone."""
import json
import sys


def assess(rows):
    qualified=set()
    paid=set()
    refunds=set()
    for row in rows:
        key=row["buyer"]
        if not isinstance(key,str) or not key.strip():
            raise ValueError("Use a stable anonymous buyer ID")
        if row["source"]!="independent" or row["price_usd"]!=149:
            continue
        if row["qualified"] is not True or row["saw_scope"] is not True:
            continue
        qualified.add(key)
        if row["status"] in ("paid","refund"):
            paid.add(key)
        if row["status"]=="refund":
            refunds.add(key)
    if refunds:
        decision="review refunds before further sales"
    elif paid:
        decision="deliver and measure use, no scale claim"
    elif len(qualified)>=10:
        decision="stop this offer and inspect objections"
    else:
        decision="insufficient independent observations"
    return dict(exposed=len(qualified),paid=len(paid),refunded=len(refunds),decision=decision)


if __name__=="__main__":
    print(json.dumps(assess(json.load(sys.stdin))))
