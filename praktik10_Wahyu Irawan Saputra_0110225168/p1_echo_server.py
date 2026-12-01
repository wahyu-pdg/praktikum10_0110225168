import socket
import sys
import threading

HOST, PORT = "127.0.0.1", 5000


def tangani_klien(conn, addr):
    print(f"[+] Terhubung: {addr}")

    with conn:
        try:
            while True:
                data = conn.recv(1024)

                if not data:
                    break

                pesan = data.decode("utf-8")
                print(f"    dari {addr[1]}: {pesan}")

                conn.sendall(f"ECHO: {pesan}".encode("utf-8"))

        except ConnectionError as e:
            print(f"[!] Koneksi bermasalah {addr}: {e}")

    print(f"[-] Terputus: {addr}")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

        if sys.platform == "win32":
            server.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_EXCLUSIVEADDRUSE,
                1
            )
        else:
            server.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_REUSEADDR,
                1
            )

        server.bind((HOST, PORT))
        server.listen()

        # Timeout agar server bisa memeriksa penghentian program
        server.settimeout(1.0)

        print(
            f"Server mendengarkan di {HOST}:{PORT} "
            "(Tekan Ctrl+C untuk berhenti)"
        )

        try:
            while True:
                try:
                    conn, addr = server.accept()
                    

                    threading.Thread(
                        target=tangani_klien,
                        args=(conn, addr),
                        daemon=True
                    ).start()

                except socket.timeout:
                    continue

        except KeyboardInterrupt:
            print("\n[!] Server dihentikan dengan aman.")


if __name__ == "__main__":
    main()
