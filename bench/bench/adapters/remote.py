"""Run a local model adapter on another machine (a rented GPU box) while the harness stays here.

The box runs `python -m bench.model_server --system <s> --config <c> --device cuda`, which builds the same adapter
with the same configuration; the harness reaches it through a tunnel when `<TOOL>_BASE_URL` is set in the
environment (e.g. BARDS_BASE_URL, GLINER2_BASE_URL, TABULARIS_BASE_URL). The configuration is not changed, so runs
are named, hashed and scored as local ones; `meta.json` records the server's device and versions. The server returns
the adapter's own raw response, and `parse` runs here as always.
"""

from __future__ import annotations

import os

from bench.adapters.http import request_json


def _remote(adapter) -> str | None:
    url = os.environ.get(f"{adapter.config['tool'].upper()}_BASE_URL")
    return url.rstrip("/") if url else None


def remote_capable(cls):
    """Class decorator: the adapter's own call/versions/preflight run locally unless <TOOL>_BASE_URL is set."""
    local_call, local_versions, local_preflight = cls.call, cls.versions, cls.preflight

    def preflight(self) -> None:
        if not _remote(self):
            return local_preflight(self)
        health = request_json("GET", _remote(self) + "/health", {}, timeout=30)
        served = {k: v for k, v in health["config"].items() if k != "device"}
        if served != self.config:
            raise RuntimeError(f"{_remote(self)} serves a different configuration than this run's")

    def versions(self) -> dict[str, str]:
        if not _remote(self):
            return {**local_versions(self), "device": self.config.get("device", "cpu")}
        health = request_json("GET", _remote(self) + "/health", {}, timeout=30)
        return {**health["versions"], "mode": "remote", "device": str(health["device"]), "gpu": str(health.get("gpu"))}

    def call(self, text, lang):
        if not _remote(self):
            return local_call(self, text, lang)
        r = request_json("POST", _remote(self) + "/call", {}, {"text": text, "lang": lang},
                         timeout=self.config.get("timeout_s", 600))
        return r["raw"], r["billed"], r["version"]

    cls.call, cls.versions, cls.preflight = call, versions, preflight
    return cls
