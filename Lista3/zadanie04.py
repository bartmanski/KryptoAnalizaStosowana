"""Zadanie 4: ukrywanie dowolnych bajtow w HTML przez data URI."""
import base64


def hide_bytes(payload: bytes) -> bytes:
    encoded = base64.b64encode(payload).decode("ascii")
    return f"<img alt='diagram' src='data:application/octet-stream;base64,{encoded}'>".encode()


def recover_bytes(document: bytes) -> bytes:
    marker = b"base64,"
    start = document.index(marker) + len(marker)
    end = document.index(b"'", start)
    return base64.b64decode(document[start:end])


if __name__ == "__main__":
    hidden = bytes(range(256))
    html = hide_bytes(hidden)
    assert recover_bytes(html) == hidden
    print(html[:80], "...")