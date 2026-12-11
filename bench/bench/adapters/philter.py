"""Philter (Philterd), self-hosted: the `philterd/philter` container's /api/explain endpoint, which redacts the text and
returns the spans it applied with their character offsets and Philter's filter type.

Config (systems.yaml): `base_url` (the container, e.g. https://127.0.0.1:18080; its certificate is self-signed),
`policy` (the policy name the run uses) and `policy_file` (a policy JSON under config/, installed in Philter before the
run so the run is reproducible from the repo). Key: PHILTER_API_KEY, the container's bootstrap API key.

Offsets: Philter is Java, so its offsets count UTF-16 code units; they are converted to Python's code points, and every
span is checked against the text it claims to cover. A span that does not match is counted as unresolved.
"""

from __future__ import annotations

import hashlib
import json
import ssl
import urllib.error
import urllib.request

from bench.adapters.base import Adapter, Parsed, Span
from bench.adapters.http import HTTPStatusError, env
from bench.data import get_config_dir


def utf16_to_codepoints(text: str) -> list[int]:
    """index[i] = the code-point offset of UTF-16 offset i (one entry past the end too)."""
    index = []
    for cp, ch in enumerate(text):
        index.extend([cp] * (2 if ord(ch) > 0xFFFF else 1))
    index.append(len(text))
    return index


class PhilterAdapter(Adapter):
    name = "philter"

    def __init__(self, config: dict, context: dict | None = None):
        super().__init__(config, context)
        self._policy_ready = False

    # -- HTTP ------------------------------------------------------------------------------------------------------
    def _request(self, method: str, path: str, data: bytes | None = None, content_type: str | None = None,
                 extra: dict | None = None, timeout: float = 120.0):
        headers = {"Authorization": f"Bearer {env('PHILTER_API_KEY')}", "Accept": "application/json", **(extra or {})}
        if content_type:
            headers["Content-Type"] = content_type
        req = urllib.request.Request(self.config["base_url"].rstrip("/") + path, data=data, method=method, headers=headers)
        ctx = ssl._create_unverified_context() if self.config.get("insecure_tls", True) else None  # self-signed, local
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                body = resp.read().decode("utf-8")
                return resp.status, (json.loads(body) if body.strip() else None), dict(resp.headers)
        except urllib.error.HTTPError as e:
            raise HTTPStatusError(e.code, e.read().decode("utf-8", "replace")) from None

    def _policy_json(self) -> dict:
        return json.loads((get_config_dir() / self.config["policy_file"]).read_text(encoding="utf-8"))

    def _ensure_policy(self) -> None:
        """Install the policy file under the configured name, or replace it when Philter holds something else."""
        if self._policy_ready:
            return
        name, want = self.config["policy"], self._policy_json()
        body = json.dumps(want).encode("utf-8")
        try:
            _, have, headers = self._request("GET", f"/api/policies/{name}")
        except HTTPStatusError as e:
            if e.status != 404:
                raise
            self._request("POST", f"/api/policies?name={name}", body, "application/json")
        else:
            if have != want:
                etag = headers.get("ETag") or headers.get("Etag")
                self._request("PUT", f"/api/policies/{name}", body, "application/json", {"If-Match": etag} if etag else {})
        self._policy_ready = True

    # -- adapter interface -----------------------------------------------------------------------------------------
    def preflight(self) -> None:
        env("PHILTER_API_KEY")
        self._policy_json()

    def versions(self) -> dict[str, str]:
        out = {"policy_sha256": hashlib.sha256(json.dumps(self._policy_json(), sort_keys=True).encode()).hexdigest()[:16],
               "image": self.config.get("image", "")}
        try:
            _, docs, _ = self._request("GET", "/v3/api-docs", timeout=30)
            out["philter"] = str((docs or {}).get("info", {}).get("version"))
        except Exception as e:  # noqa: BLE001 - versions are reported, a failure to fetch them is recorded
            out["philter_error"] = f"{type(e).__name__}: {e}"[:200]
        return out

    def call(self, text, lang):
        self._ensure_policy()
        _, raw, _ = self._request("POST", f"/api/explain?p={self.config['policy']}", text.encode("utf-8"),
                                  "text/plain; charset=utf-8", timeout=self.config.get("timeout_s", 300))
        spans = ((raw or {}).get("explanation") or {}).get("appliedSpans") or []
        return raw, {"requests": 1, "characters": len(text), "spans": len(spans)}, None

    def parse(self, raw, text, lang):
        index = utf16_to_codepoints(text)
        spans, unresolved, bad = [], 0, []
        for s in ((raw or {}).get("explanation") or {}).get("appliedSpans") or []:
            if not s.get("applied", True) or s.get("ignored"):
                continue
            a, b = s["characterStart"], s["characterEnd"]
            if not (0 <= a < b < len(index)):
                unresolved += 1; bad.append(s); continue
            start, end = index[a], index[b]
            if s.get("text") is not None and text[start:end] != s["text"]:
                unresolved += 1; bad.append(s); continue
            spans.append(Span(start, end, s["filterType"], s.get("confidence")))
        spans.sort(key=lambda x: (x.start, x.end, x.type))
        return Parsed(spans, unresolved, [{"text": x.get("text"), "type": x.get("filterType")} for x in bad])
