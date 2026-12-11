"""A Hugging Face token-classification model with B-/I- labels, local, decoded the way such model cards show it
(first used for tabularisai/eu-pii-safeguard, whose card runs `AutoModelForTokenClassification`, takes the argmax label
per token and skips O; it gives no threshold, no aggregation and no windowing):

  1. Windows of `max_input_tokens` (the model's training length) from chunk.split, overlapping `overlap_tokens`. Per
     token: the softmax over all labels.
  2. A token seen in more than one window gets the mean of its probabilities there; its label is the argmax.
  3. Spans: a B-X token starts a span of type X; an I-X token continues a span of type X and otherwise starts one (the
     usual lenient reading); O ends the current span. A span runs from its first token's first non-space character to
     its last token's end, with edge punctuation trimmed.

raw/ keeps the label list and, per window, each token's start, end and probabilities (>= 1e-4, 4 decimals).
`threshold` drops spans whose mean chosen-label probability is lower (default 0: the card's plain argmax).

Config: `model`, `revision` (pinned), `max_input_tokens`, `overlap_tokens`, `threshold`.
"""

from __future__ import annotations

import importlib.metadata

from bench.adapters.base import Adapter, Parsed, Span
from bench.adapters.remote import remote_capable
from bench.chunk import split

_MIN_P = 1e-4
_TRIM_END = ".,;:!?)]}\"'»"
_TRIM_START = "([{\"'«„"


@remote_capable
class TokenClassifierAdapter(Adapter):
    name = "token_classifier"

    def __init__(self, config: dict, context: dict | None = None):
        super().__init__(config, context)
        self.max_input_tokens = config.get("max_input_tokens", 256)
        self._tok = self._model = None

    def _load(self):
        if self._model is None:
            from transformers import AutoModelForTokenClassification, AutoTokenizer

            kw = {"revision": self.config["revision"]}
            self._tok = AutoTokenizer.from_pretrained(self.config["model"], **kw)
            self._model = AutoModelForTokenClassification.from_pretrained(self.config["model"], **kw).eval()
            self._model.to(self.config.get("device", "cpu"))
            id2label = {int(k): v for k, v in self._model.config.id2label.items()}
            self._labels = [id2label[i] for i in range(len(id2label))]
        return self._tok, self._model

    def versions(self) -> dict[str, str]:
        out = {p: importlib.metadata.version(p) for p in ("torch", "transformers")}
        out[self.config["model"]] = self.config["revision"]
        return out

    def _count(self, text: str) -> int:
        return len(self._tok(text)["input_ids"])  # special tokens included

    def call(self, text, lang):
        import torch

        tok, model = self._load()
        windows = split(text, self.max_input_tokens, self._count, self.config.get("overlap_tokens", 64))
        out = []
        for w in windows:
            enc = tok(text[w.start:w.end], return_offsets_mapping=True, return_tensors="pt", truncation=True,
                      max_length=self.max_input_tokens)
            offsets = enc.pop("offset_mapping")[0].tolist()
            with torch.inference_mode():
                probs = model(**enc.to(model.device)).logits[0].float().softmax(-1).cpu().tolist()
            tokens = []
            for (s, e), p in zip(offsets, probs):
                if e <= s:
                    continue
                s, e = s + w.start, e + w.start
                while s < e - 1 and text[s].isspace():  # sentencepiece offsets may include the leading space
                    s += 1
                tokens.append([s, e, {str(i): round(x, 4) for i, x in enumerate(p) if x >= _MIN_P}])
            out.append({"window": [w.start, w.end], "tokens": tokens})
        version = f"{self.config['model']}@{self.config['revision'][:12]}"
        return {"labels": self._labels, "windows": out}, {"windows": len(windows)}, version

    def parse(self, raw, text, lang):
        return Parsed(decode(text, raw, self.config.get("threshold", 0.0)))


def decode(text: str, raw: dict, threshold: float = 0.0) -> list[Span]:
    labels = raw["labels"]
    acc: dict[int, list] = {}  # token start -> [end, summed probabilities, windows seen]
    for win in raw["windows"]:
        for s, e, probs in win["tokens"]:
            a = acc.setdefault(s, [e, [0.0] * len(labels), 0])
            a[0] = max(a[0], e)
            for i, p in probs.items():
                a[1][int(i)] += p
            a[2] += 1

    spans: list[list] = []  # [start, end, type, [chosen-label probabilities]]
    cur = None
    for s in sorted(acc):
        e, summed, n = acc[s]
        mean = [p / n for p in summed]
        k = max(range(len(labels)), key=mean.__getitem__)
        lab = labels[k]
        if lab == "O" or "-" not in lab:
            cur = None
            continue
        tag, typ = lab.split("-", 1)
        if cur is not None and tag == "I" and cur[2] == typ:
            cur[1] = e
            cur[3].append(mean[k])
        else:
            cur = [s, e, typ, [mean[k]]]
            spans.append(cur)

    out = []
    for s, e, typ, ps in spans:
        while s < e and text[s] in _TRIM_START:
            s += 1
        while e > s and (text[e - 1] in _TRIM_END or text[e - 1].isspace()):
            e -= 1
        score = sum(ps) / len(ps)
        if e > s and score >= threshold:
            out.append(Span(s, e, typ, round(score, 6)))
    return out
