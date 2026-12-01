import socket
import json
import struct

def kirim_json_salah(sock, obj):
    payload = json.dumps(obj).encode("utf-8")
    sock.sendall(struct.pack("<I", len(payload)) + payload)

with socket.create_connection(("127.0.0.1", 5100)) as s:
    s.settimeout(2)

    kirim_json_salah(s, {
        "op": "tambah",
        "a": 2,
        "b": 3
    })

    try:
        print(s.recv(1024))
    except TimeoutError:
        print("Timeout: server tidak mengirim balasan")