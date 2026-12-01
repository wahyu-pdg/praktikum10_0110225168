
import socket

HOST, PORT = "127.0.0.1", 5000

with socket.create_connection((HOST, PORT)) as s:
    print("Terhubung ke server!")

    while True:
        teks = input("Pesan (kosong = keluar): ")

        if not teks:
            print("Keluar dari server.")
            break

        s.sendall(teks.encode("utf-8"))

        balasan = s.recv(1024).decode("utf-8")
        print("Balasan:", balasan)
