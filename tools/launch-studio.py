#!/usr/bin/env python3
"""Zero-dependency localhost web server for Design Skills Studio UI.

Serves studio/ (HTML, CSS, JS) and exposes safe localhost-only JSON APIs for
inspecting a target project's frontend/backend boundaries, checking WCAG 2.2
contrast, and managing .design/profile.json with strict overwrite protection.

Usage:
  python tools/launch-studio.py --path /path/to/your-project
  python tools/launch-studio.py --path . --port 4173 --no-browser
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import subprocess
import sys
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse


REPO_ROOT = Path(__file__).resolve().parent.parent
STUDIO_DIR = REPO_ROOT / "studio"
ASSETS_DIR = REPO_ROOT / "assets"
TOOLS_DIR = REPO_ROOT / "tools"


def _run_tool_json(script: str, args: List[str]) -> tuple[int, Dict[str, Any]]:
    proc = subprocess.run(
        [sys.executable, str(TOOLS_DIR / script), *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    raw = proc.stdout.strip()
    try:
        data = json.loads(raw) if raw else {"error": proc.stderr.strip() or "No output"}
    except json.JSONDecodeError:
        data = {"output": raw, "error": proc.stderr.strip()}
    return proc.returncode, data


def create_server(target_dir: Path, host: str = "127.0.0.1", port: int = 4173) -> ThreadingHTTPServer:
    target_resolved = target_dir.resolve()

    class StudioHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _send_json(self, status: int, payload: Dict[str, Any]) -> None:
            body = json.dumps(payload, indent=2).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _send_file(self, base_dir: Path, rel_path: str) -> None:
            try:
                candidate = (base_dir / rel_path).resolve()
                candidate.relative_to(base_dir.resolve())
            except (ValueError, OSError):
                self._send_json(HTTPStatus.FORBIDDEN, {"error": "Forbidden path"})
                return

            if not candidate.is_file():
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
                return

            mime, _ = mimetypes.guess_type(str(candidate))
            if candidate.suffix == ".js":
                mime = "application/javascript; charset=utf-8"
            elif candidate.suffix == ".css":
                mime = "text/css; charset=utf-8"
            elif candidate.suffix == ".html":
                mime = "text/html; charset=utf-8"
            elif candidate.suffix == ".svg":
                mime = "image/svg+xml"
            else:
                mime = mime or "application/octet-stream"

            data = candidate.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/api/health":
                self._send_json(HTTPStatus.OK, {"ok": True, "target": str(target_resolved)})
                return

            if path == "/api/inspect":
                rc, data = _run_tool_json("inspect-frontend.py", ["--path", str(target_resolved), "--json"])
                self._send_json(HTTPStatus.OK if rc == 0 else HTTPStatus.INTERNAL_SERVER_ERROR, data)
                return

            if path == "/api/profile":
                _, data = _run_tool_json("design-profile.py", ["show", "--path", str(target_resolved), "--json"])
                self._send_json(HTTPStatus.OK, data)
                return

            if path in ("/", "/index.html"):
                self._send_file(STUDIO_DIR, "index.html")
                return

            if path.startswith("/assets/"):
                self._send_file(ASSETS_DIR, path[len("/assets/") :])
                return

            self._send_file(STUDIO_DIR, path.lstrip("/"))

        def do_POST(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length > 256_000:
                self._send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "Payload too large"})
                return

            raw_body = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
            try:
                body = json.loads(raw_body)
            except json.JSONDecodeError:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON body"})
                return
            if not isinstance(body, dict):
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "JSON body must be an object"})
                return

            if parsed.path == "/api/profile":
                args = [
                    "init",
                    "--path",
                    str(target_resolved),
                    "--name",
                    str(body.get("name", "My Project")),
                    "--direction",
                    str(body.get("direction", "editorial")),
                    "--primary",
                    str(body.get("primary", "#0F6B52")),
                    "--animation",
                    str(body.get("animation", "Apple-inspired Fluid Motion")),
                    "--intensity",
                    str(body.get("intensity", "balanced")),
                    "--json",
                ]
                if body.get("approveOverwrite") is True:
                    args.append("--approve-overwrite")

                rc, data = _run_tool_json("design-profile.py", args)
                if rc == 2:
                    self._send_json(HTTPStatus.CONFLICT, data)
                elif rc != 0:
                    self._send_json(HTTPStatus.BAD_REQUEST, data)
                else:
                    self._send_json(HTTPStatus.OK, data)
                return

            if parsed.path == "/api/contrast":
                fg = str(body.get("fg", ""))
                bg = str(body.get("bg", ""))
                target_ratio = str(body.get("target", 4.5))
                rc, data = _run_tool_json(
                    "check-contrast.py",
                    ["--fg", fg, "--bg", bg, "--target", target_ratio, "--json"],
                )
                status = HTTPStatus.OK if rc in (0, 1) else HTTPStatus.BAD_REQUEST
                self._send_json(status, data)
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Unknown API route"})

    return ThreadingHTTPServer((host, port), StudioHandler)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Launch the local Design Skills Studio Web UI.")
    parser.add_argument("--path", type=Path, default=Path("."), help="Target project directory to inspect")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1 localhost only)")
    parser.add_argument("--port", type=int, default=4173, help="Port number (default: 4173, 0 for auto)")
    parser.add_argument("--no-browser", action="store_true", help="Do not open the system browser automatically")
    args = parser.parse_args(argv)

    if not args.path.is_dir():
        print(f"Target directory not found: {args.path}", file=sys.stderr)
        return 1

    server = create_server(args.path, host=args.host, port=args.port)
    bound_host, bound_port = server.server_address
    url = f"http://{bound_host}:{bound_port}/"
    print(f"Design Skills Studio running at {url}")
    print(f"Connected workspace: {args.path.resolve()} (Frontend Preservation Mode ON)")
    print("Press Ctrl+C to stop.")

    if not args.no_browser:
        webbrowser.open(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Design Skills Studio.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
