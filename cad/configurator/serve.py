#!/usr/bin/env python3
"""Loopback-only Porta John cap configurator with strict native preview builds."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import subprocess
import sys
import tempfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
CAD = HERE.parent
ROOT = CAD.parent
sys.path.insert(0, str(CAD / "scripts"))
sys.path.insert(0, str(CAD / "keycaps/tools"))
from cad import sculta_binary
from cap_parameters import DEFAULT, SCHEMA, validate
from build_smooth_caps import common_source

MAX_REQUEST = 64 * 1024
BUILD_TIMEOUT = 120
STATIC = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}


def validate_request(payload, build=False):
    expected = {"parameters", "kind"} if build else {"parameters"}
    if not isinstance(payload, dict) or set(payload) != expected:
        raise ValueError("unexpected or missing request fields")
    parameters = validate(payload["parameters"])
    if build and payload["kind"] not in ("standard", "saddle"):
        raise ValueError("kind must be standard or saddle")
    return parameters


def build_candidate(payload):
    parameters = validate_request(payload, build=True)
    kind = payload["kind"]
    source = common_source(kind, parameters)
    digest = hashlib.sha256(source.encode()).hexdigest()
    try:
        binary = sculta_binary()
    except RuntimeError as exc:
        return 503, {"status": "ERROR", "error": str(exc)}
    with tempfile.TemporaryDirectory(prefix="porta-config-") as directory:
        work = Path(directory)
        source_path = work / "candidate.sculta"
        glb = work / "candidate.glb"
        png = work / "candidate.png"
        source_path.write_text(source)
        command = [
            binary, "eval", "--strict", "--scene", "--unit", "mm",
            "--out", str(glb), "--render", str(png), "--size", "2048",
            "--view", "iso", str(source_path),
        ]
        try:
            result = subprocess.run(command, cwd=ROOT, capture_output=True,
                                    text=True, timeout=BUILD_TIMEOUT, check=False)
        except subprocess.TimeoutExpired:
            return 504, {"status": "FAIL", "error": "Strict build timed out"}
        except OSError as exc:
            return 503, {"status": "ERROR", "error": str(exc)}
        log = (result.stdout + "\n" + result.stderr)[-12000:]
        if result.returncode or not glb.is_file() or not png.is_file():
            return 422, {"status": "FAIL", "error": "Strict build did not produce both outputs",
                         "log": log, "source_sha256": digest}
        if glb.stat().st_size > 32 * 1024 * 1024 or png.stat().st_size > 16 * 1024 * 1024:
            return 422, {"status": "FAIL", "error": "Preview exceeds local size limit", "log": log}
        return 200, {
            "status": "STRICT_PASS",
            "scope": "Experimental candidate; connectivity, dimensional fidelity, wall thickness and fit not certified.",
            "source_sha256": digest,
            "engine_revision": (CAD / "SCULTA_REVISION").read_text().strip(),
            "log": log, "source": source,
            "glb_base64": base64.b64encode(glb.read_bytes()).decode("ascii"),
            "png_base64": base64.b64encode(png.read_bytes()).decode("ascii"),
        }


class Handler(BaseHTTPRequestHandler):
    def send_bytes(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; img-src 'self' data: blob:; "
                         "script-src 'self'; style-src 'self'; object-src 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, value):
        self.send_bytes(status, "application/json; charset=utf-8",
                        json.dumps(value, allow_nan=False).encode())

    def allowed_hosts(self):
        port = self.server.server_port
        return {f"127.0.0.1:{port}", f"localhost:{port}"}

    def check_host(self):
        if self.headers.get("Host") not in self.allowed_hosts():
            self.send_json(403, {"error": "Only local loopback hosts are allowed"})
            return False
        return True

    def do_GET(self):
        if not self.check_host():
            return
        path = urlsplit(self.path).path
        if path in STATIC:
            filename, content_type = STATIC[path]
            self.send_bytes(200, content_type, (HERE / filename).read_bytes())
        elif path in ("/api/schema", "/api/defaults"):
            source = SCHEMA if path == "/api/schema" else DEFAULT
            self.send_bytes(200, "application/json", source.read_bytes())
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if not self.check_host():
            return
        origin = self.headers.get("Origin")
        if origin is not None and origin not in {"http://" + host for host in self.allowed_hosts()}:
            self.send_json(403, {"error": "Cross-origin requests are not allowed"})
            return
        if self.path not in ("/api/validate", "/api/build"):
            self.send_json(404, {"error": "Not found"})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "Expected application/json"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_REQUEST:
                self.send_json(413, {"error": "Invalid request size"})
                return
            payload = json.loads(self.rfile.read(length))
            if self.path == "/api/validate":
                validate_request(payload)
                self.send_json(200, {"status": "VALID_INPUT"})
            else:
                status, result = build_candidate(payload)
                self.send_json(status, result)
        except (ValueError, TypeError, UnicodeError, OverflowError) as exc:
            self.send_json(400, {"error": str(exc)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error("port must be between 1024 and 65535")
    # Deliberately single-threaded: at most one native build runs at once.
    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Porta John configurator: http://127.0.0.1:{args.port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
