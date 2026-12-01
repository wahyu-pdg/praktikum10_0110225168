
import socket
import threading

from framing import kirim_json, terima_json


def layani(conn, addr):
    print("[+] Klien terhubung:", addr)

    with conn:
        try:
            while True:
                req = terima_json(conn)

                if req.get("op") in ("tambah", "kali"):

                    if "a" not in req or "b" not in req:
                        kirim_json(conn, {
                            "ok": False,
                            "error": "parameter a dan b wajib diisi"
                        })

                    elif req["op"] == "tambah":
                        kirim_json(conn, {
                            "ok": True,
                            "hasil": req["a"] + req["b"]
                        })

                    elif req["op"] == "kali":
                        kirim_json(conn, {
                            "ok": True,
                            "hasil": req["a"] * req["b"]
                        })

                else:
                    kirim_json(conn, {
                        "ok": False,
                        "error": "operasi tak dikenal"
                    })

        except ConnectionError:
            print("Klien terputus:", addr)


with socket.socket() as srv:
    srv.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    srv.bind(("127.0.0.1", 5100))
    srv.listen()

    print("Server JSON di port 5100")

    while True:
        conn, addr = srv.accept()

        threading.Thread(
            target=layani,
            args=(conn, addr),
            daemon=True
        ).start()
