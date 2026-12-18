"""Compare office and home delivery for employee welcome kits."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/workflows/plan",
        {
            "template": "welcome-kits",
            "people": 12,
            "zip": "02139",
            "delivery": "office",
            "product": "kit",
            "budgetCents": 55000
        }
    ],
    [
        "/v1/workflows/plan",
        {
            "template": "welcome-kits",
            "people": 12,
            "zip": "02139",
            "delivery": "individual",
            "product": "kit",
            "budgetCents": 55000
        }
    ]
]


def summarize(responses):
    left, right = responses
    for k in ("zip", "people", "template", "budgetCents", "currency", "needBy"):
        if left.get(k) != right.get(k):
            raise ValueError("Mismatched " + k)
    if left["currency"] != "USD" or any(
            plan["taxIncluded"] is not False for plan in responses):
        raise ValueError("Expected pre-tax USD estimates")
    office, home = left["selected"], right["selected"]
    if (office["delivery"], home["delivery"]) != ("office", "individual"):
        raise ValueError("Need one plan of each kind")
    for key in ("items", "merchandiseCents", "product"):
        if office[key] != home[key]:
            raise ValueError("Different merchandise")
    return {
        "office_cents": office["totalCents"],
        "individual_cents": home["totalCents"],
        "extra_freight_cents": home["shippingCents"] - office["shippingCents"],
        "remaining_cents": left["budgetCents"] - home["totalCents"],
        "issues": [r["issues"] for r in responses],
    }


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
