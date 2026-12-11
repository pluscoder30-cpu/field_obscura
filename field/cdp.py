"""Minimal dependency-free CDP client (RFC 6455 WebSocket, client side).

Written for the Obscura programme because this box carries no Python
websocket library and the programme's terms bar new downloads. Speaks
just enough of the protocol to carry Chrome DevTools Protocol JSON
messages to a local `obscura serve` endpoint: handshake, masked text
frames, fragmentation, ping/pong, close.
"""

from __future__ import annotations

import base64
import json
import os
import socket
import struct
import urllib.request


def ws_connect(ws_url: str, timeout: float = 30.0) -> "WS":
    # ws://127.0.0.1:9222/devtools/page/<id>
    rest = ws_url[len("ws://"):]
    hostport, _, path = rest.partition("/")
    host, _, port = hostport.partition(":")
    sock = socket.create_connection((host, int(port or 80)), timeout=timeout)
    key = base64.b64encode(os.urandom(16)).decode()
    req = (
        f"GET /{path} HTTP/1.1\r\nHost: {hostport}\r\n"
        "Upgrade: websocket\r\nConnection: Upgrade\r\n"
        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
    )
    sock.sendall(req.encode())
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            raise ConnectionError("handshake closed early")
        buf += chunk
    head, _, rest_bytes = buf.partition(b"\r\n\r\n")
    if b"101" not in head.split(b"\r\n", 1)[0]:
        raise ConnectionError(f"handshake refused: {head[:200]!r}")
    return WS(sock, rest_bytes)


class WS:
    def __init__(self, sock: socket.socket, prefetched: bytes = b""):
        self.sock = sock
        self.buf = bytearray(prefetched)

    def _read(self, n: int) -> bytes:
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError("socket closed")
            self.buf.extend(chunk)
        out = bytes(self.buf[:n])
        del self.buf[:n]
        return out

    def send_text(self, text: str) -> None:
        data = text.encode("utf-8")
        mask = os.urandom(4)
        header = bytearray([0x81])
        ln = len(data)
        if ln < 126:
            header.append(0x80 | ln)
        elif ln < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack(">H", ln))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack(">Q", ln))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(bytes(header) + masked)

    def recv_msg(self) -> str:
        payload = bytearray()
        while True:
            b0, b1 = self._read(2)
            fin = b0 & 0x80
            opcode = b0 & 0x0F
            ln = b1 & 0x7F
            if ln == 126:
                ln = struct.unpack(">H", self._read(2))[0]
            elif ln == 127:
                ln = struct.unpack(">Q", self._read(8))[0]
            if b1 & 0x80:
                mask = self._read(4)
                raw = bytes(b ^ mask[i % 4] for i, b in enumerate(self._read(ln)))
            else:
                raw = self._read(ln)
            if opcode == 0x9:  # ping -> pong
                self._send_control(0xA, raw)
                continue
            if opcode == 0x8:
                raise ConnectionError("close frame received")
            if opcode in (0x1, 0x2, 0x0):
                payload.extend(raw)
                if fin:
                    return payload.decode("utf-8", "replace")
            # control frames with fin set just fall through

    def _send_control(self, opcode: int, data: bytes) -> None:
        mask = os.urandom(4)
        header = bytearray([0x80 | opcode, 0x80 | len(data)])
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(bytes(header) + masked)

    def close(self) -> None:
        try:
            self._send_control(0x8, b"")
        except Exception:
            pass
        try:
            self.sock.close()
        except Exception:
            pass


class CDP:
    """One CDP connection over one websocket.

    With `session_id` set (flatten-mode Target attach), every call
    carries the session id in its envelope, as the protocol requires.
    """

    def __init__(self, ws: WS, session_id: str | None = None):
        self.ws = ws
        self.session_id = session_id
        self._next_id = 0
        self.events: list[dict] = []

    def call(self, method: str, params: dict | None = None, timeout: float = 60.0) -> dict:
        self._next_id += 1
        mid = self._next_id
        self.ws.sock.settimeout(timeout)
        envelope: dict = {"id": mid, "method": method, "params": params or {}}
        if self.session_id:
            envelope["sessionId"] = self.session_id
        self.ws.send_text(json.dumps(envelope))
        while True:
            msg = json.loads(self.ws.recv_msg())
            if msg.get("id") == mid and msg.get("sessionId") == self.session_id:
                if "error" in msg:
                    raise CDPError(method, msg["error"])
                return msg.get("result", {})
            self.events.append(msg)

    def close(self) -> None:
        self.ws.close()


class CDPError(Exception):
    def __init__(self, method: str, error: dict):
        super().__init__(f"{method}: {error}")
        self.method = method
        self.error = error


def http_json(url: str, timeout: float = 10.0):
    with urllib.request.urlopen(url, timeout=timeout) as fh:
        return json.loads(fh.read().decode("utf-8"))


def page_session(port: int, timeout: float = 30.0) -> CDP:
    """Create a page target on the browser endpoint and attach (flatten)."""
    version = http_json(f"http://127.0.0.1:{port}/json/version", timeout=timeout)
    browser = CDP(ws_connect(version["webSocketDebuggerUrl"], timeout=timeout))
    created = browser.call("Target.createTarget", {"url": "about:blank"})
    target_id = created["targetId"]
    attached = browser.call(
        "Target.attachToTarget", {"targetId": target_id, "flatten": True})
    browser.session_id = attached["sessionId"]
    return browser
