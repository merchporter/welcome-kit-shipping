"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert out["extra_freight_cents"] == 8030
    assert out["remaining_cents"] == 1000
    data[1]["people"] += 1
    try:
        summarize(data)
    except ValueError:
        pass
    else:
        raise AssertionError("Different cohorts cannot be compared")


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
