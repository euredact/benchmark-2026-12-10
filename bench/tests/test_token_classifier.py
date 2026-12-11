"""The generic B-/I- token-classifier decoder (tabularisai/eu-pii-safeguard) on hand-made raw output."""

from bench.adapters.base import Span
from bench.adapters.token_classifier import decode

LABELS = ["O", "B-FIRSTNAME", "I-FIRSTNAME", "B-LASTNAME", "I-LASTNAME", "B-EMAIL", "I-EMAIL"]


def tok(text, piece, probs, start=0):
    s = text.index(piece, start)
    return [s, s + len(piece), {str(k): v for k, v in probs.items()}]


def raw(*windows):
    return {"labels": LABELS, "windows": [{"window": [0, 0], "tokens": list(w)} for w in windows]}


def test_b_then_i_of_the_same_type_is_one_span_and_o_ends_it():
    t = "Mail Annika Lindqvist now."
    r = raw([tok(t, "Mail", {0: 1.0}), tok(t, "Ann", {1: 0.9, 0: 0.1}), tok(t, "ika", {2: 0.8, 0: 0.2}),
             tok(t, "Lindqvist", {3: 0.7, 0: 0.3}), tok(t, "now", {0: 1.0})])
    assert decode(t, r) == [Span(5, 11, "FIRSTNAME", round((0.9 + 0.8) / 2, 6)), Span(12, 21, "LASTNAME", 0.7)]


def test_an_i_without_a_matching_span_starts_one_and_edge_punctuation_is_trimmed():
    t = "(anna@example.se)."
    r = raw([tok(t, "(anna", {6: 0.6, 0: 0.4}), tok(t, "@example.se).", {6: 0.9, 0: 0.1})])
    assert decode(t, r) == [Span(1, 16, "EMAIL", 0.75)]


def test_overlapping_windows_are_averaged_before_the_argmax():
    t = "Annika"
    r = raw([tok(t, "Annika", {1: 0.8, 0: 0.2})], [tok(t, "Annika", {1: 0.2, 0: 0.8})], [tok(t, "Annika", {1: 0.6, 0: 0.4})])
    assert decode(t, r) == [Span(0, 6, "FIRSTNAME", round(1.6 / 3, 6))]  # mean O 0.4667 < 0.5333


def test_threshold_drops_weak_spans():
    t = "Annika"
    r = raw([tok(t, "Annika", {1: 0.45, 0: 0.40, 3: 0.15})])
    assert decode(t, r, threshold=0.5) == []
    assert decode(t, r) == [Span(0, 6, "FIRSTNAME", 0.45)]
