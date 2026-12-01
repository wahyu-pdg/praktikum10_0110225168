
import socket, threading, time, xmlrpc.client
from xmlrpc.server import SimpleXMLRPCServer
from framing import kirim_json, terima_json

N = 1000

def server_socket():
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 5100))
    srv.listen()

    def layani():
        conn, _ = srv.accept()
        with conn:
            try:
                while True:
                    req = terima_json(conn)
                    kirim_json(conn, {"hasil": req["a"] + req["b"]})
            except ConnectionError:
                pass

    threading.Thread(target=layani, daemon=True).start()


def server_rpc():
    s = SimpleXMLRPCServer(
        ("127.0.0.1", 8100),
        logRequests=False
    )
    s.register_function(lambda a, b: a + b, "tambah")
    threading.Thread(target=s.serve_forever, daemon=True).start()


server_socket()
server_rpc()
time.sleep(0.5)

# Benchmark Socket + JSON
with socket.create_connection(("127.0.0.1", 5100)) as c:
    t = time.perf_counter()

    for i in range(N):
        kirim_json(c, {"a": i, "b": 1})
        terima_json(c)

    t_sock = time.perf_counter() - t

# Benchmark XML-RPC
proxy = xmlrpc.client.ServerProxy("http://127.0.0.1:8100/")

t = time.perf_counter()

for i in range(N):
    proxy.tambah(i, 1)

t_rpc = time.perf_counter() - t

print(f"Socket+JSON : {t_sock:.3f} s, {t_sock/N*1000:.3f} ms/panggilan")
print(f"XML-RPC     : {t_rpc:.3f} s, {t_rpc/N*1000:.3f} ms/panggilan")
