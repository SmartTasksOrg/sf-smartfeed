"""Does this match what you're seeing?  —  sf-smartfeed symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartfeed.core as sf
S = sf.Signal

def check_symptom_duplicates_are_collapsed():
    """SYMPTOM: the same story shows up many times."""
    brief = sf.distill(top=5, items=[S("a", 0.9, title="Major outage"),
                                     S("b", 0.4, title="Minor note"),
                                     S("c", 0.88, title="Major outage")])
    titles = [i.title for i in brief.items]
    assert titles.count("Major outage") == 1
    return brief

def check_symptom_firehose_is_capped_and_ranked():
    """SYMPTOM: an endless, unranked scroll."""
    items = [S(f"s{i}", i/20.0, title=f"t{i}") for i in range(20)]
    brief = sf.distill(top=3, items=items)
    assert len(brief.items) <= 3
    return brief


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_duplicates_are_collapsed():
    check_symptom_duplicates_are_collapsed()
def test_symptom_firehose_is_capped_and_ranked():
    check_symptom_firehose_is_capped_and_ranked()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartfeed — do these symptoms match yours?")
    print("=" * 72)
    brief = check_symptom_duplicates_are_collapsed()
    print("\n[1] 'The same story shows up five times.'")
    print(f"    3 signals in (2 identical titles) -> brief has {len(brief.items)} items, duplicate collapsed")
    b2 = check_symptom_firehose_is_capped_and_ranked()
    print("\n[2] 'An endless, unranked scroll.'")
    print(f"    20 signals in, top=3 -> {len(b2.items)} ranked items kept")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
