
import json
import struct


def kirim_json(sock, obj):
    payload = json.dumps(obj).encode("utf-8")

    # Header 4 byte berisi panjang pesan
    sock.sendall(struct.pack("!I", len(payload)) + payload)


def _baca_persis(sock, n):
    buf = b""

    while len(buf) < n:
        potongan = sock.recv(n - len(buf))

        if not potongan:
            raise ConnectionError("Koneksi terputus")

        buf += potongan

    return buf


def terima_json(sock):
    (panjang,) = struct.unpack("!I", _baca_persis(sock, 4))

    payload = _baca_persis(sock, panjang)

    return json.loads(payload.decode("utf-8"))
