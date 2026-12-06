import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from pricing import discounted_total, taxed_total


def test_discount_applies_to_total():
    # 10% off [999, 501] must be exactly 1350 (discount on the subtotal).
    assert discounted_total([999, 501], 0.10) == 1350


def test_no_discount():
    assert discounted_total([100, 200], 0.0) == 300


def test_tax_after_discount():
    assert taxed_total([999, 501], 0.10, 0.10) == 1485


def run_all():
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS {t.__name__}")
        except AssertionError:
            failed += 1
            print(f"FAIL {t.__name__}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(run_all())
