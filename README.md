# Compare office and home delivery for employee welcome kits

A new hire cohort of twelve gets a tee and a tote each. The program owner can hand them out on orientation day or ship one kit to each person. How much extra should the owner allow for remote onboarding?

[MerchPorter](https://merchporter.com/) can model both US shipping patterns with a representative ZIP and a group budget. This comparison keeps employee addresses out of planning.

## Try this with an agent

> Compare office delivery with separate home shipments for 12 welcome kits near ZIP 02139. Use a $550 group ceiling before tax. Show the extra freight and flag anything that still needs confirmation.

## How it works

Use the [welcome kit workflow](https://merchporter.com/workflows#welcome-kits) and its [REST schema](https://merchporter.com/v1/workflows/openapi.json). This script calls `POST /v1/workflows/plan` twice with the same `welcome-kits` template and `kit` product.

| Example result | Office | Individual |
|---|---:|---:|
| Parcels | 1 | 12 |
| Merchandise | $436.80 | $436.80 |
| Shipping | $22.90 | $103.20 |
| Pre-tax estimate | $459.70 | $540.00 |

Preserve the leading zero in the ZIP. The two requests differ only in `delivery`. For distributed teams, one representative ZIP gives a scenario to test. Confirm actual shipping and tax separately before approval.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

The sample adds $80.30 for separate delivery. It leaves $10 before tax. The example rejects mismatched headcounts, destinations or products so the difference can be attributed to the shipping plan.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/workflows/plan
{
  "template": "welcome-kits",
  "people": 12,
  "zip": "02139",
  "delivery": "office",
  "product": "kit",
  "budgetCents": 55000
}

POST /v1/workflows/plan
{
  "template": "welcome-kits",
  "people": 12,
  "zip": "02139",
  "delivery": "individual",
  "product": "kit",
  "budgetCents": 55000
}
```

Read [remote welcome kit planning](https://merchporter.com/guides/remote-employee-welcome-kits) before collecting sizes. For a nonstandard insert, [draft a separate RFQ](https://github.com/merchporter/merch-rfq-builder) and verify that the printer includes packing.

---

Published by MerchPorter · Agent examples · 06 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
