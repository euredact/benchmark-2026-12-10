from bench.adapters.philter import PhilterAdapter, utf16_to_codepoints


def _raw(*spans):
    return {"explanation": {"appliedSpans": [dict(applied=True, ignored=False, confidence=0.9, **s) for s in spans]}}


def test_utf16_offsets_after_an_emoji_are_converted():
    # Java counts the emoji as two UTF-16 units, so Philter's offsets for the name are one higher than Python's
    text = "Hi 🙂 Jan Peeters"
    assert utf16_to_codepoints(text)[6:8] == [5, 6]
    parsed = PhilterAdapter({}).parse(_raw({"characterStart": 6, "characterEnd": 17, "filterType": "PERSON",
                                            "text": "Jan Peeters"}), text, "nl")
    assert [(s.start, s.end, s.type) for s in parsed.spans] == [(5, 16, "PERSON")] and parsed.unresolved == 0


def test_span_that_does_not_match_the_text_is_unresolved_and_skipped_spans_are_ignored():
    text = "Mail jan@example.org now"
    raw = _raw({"characterStart": 5, "characterEnd": 20, "filterType": "EMAIL_ADDRESS", "text": "jan@example.org"},
               {"characterStart": 0, "characterEnd": 4, "filterType": "PERSON", "text": "Bob"})
    raw["explanation"]["appliedSpans"].append({"characterStart": 21, "characterEnd": 24, "filterType": "PERSON",
                                               "text": "now", "applied": False, "ignored": False})
    parsed = PhilterAdapter({}).parse(raw, text, "en")
    assert [(s.start, s.end) for s in parsed.spans] == [(5, 20)] and parsed.unresolved == 1
