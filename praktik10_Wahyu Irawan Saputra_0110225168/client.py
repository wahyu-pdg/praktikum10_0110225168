
import time
import grpc

import kalkulator_pb2
import kalkulator_pb2_grpc


def tambah_dengan_retry(stub, a, b):
    delays = [0.5, 1, 2]

    for percobaan in range(3):
        try:
            hasil = stub.Tambah(
                kalkulator_pb2.TambahRequest(a=a, b=b),
                timeout=2.0
            )
            return hasil.hasil

        except grpc.RpcError as e:
            status = e.code()

            if status in (
                grpc.StatusCode.UNAVAILABLE,
                grpc.StatusCode.DEADLINE_EXCEEDED
            ):
                print(
                    f"Percobaan {percobaan + 1} gagal: "
                    f"{status}"
                )

                if percobaan < 2:
                    print(
                        f"Mencoba kembali dalam "
                        f"{delays[percobaan]} detik..."
                    )
                    time.sleep(delays[percobaan])
                else:
                    print("Semua percobaan gagal.")
                    raise
            else:
                raise


def main():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = kalkulator_pb2_grpc.KalkulatorStub(channel)

        try:
            hasil = tambah_dengan_retry(stub, 2, 3)
            print("2 + 3 =", hasil)

            hasil_kali = stub.Kali(
                kalkulator_pb2.TambahRequest(a=4, b=5),
                timeout=2.0
            )
            print("4 x 5 =", hasil_kali.hasil)

            print("Hitung mundur:")
            for tick in stub.HitungMundur(
                kalkulator_pb2.HitungMundurRequest(mulai=3),
                timeout=5.0
            ):
                print("tick:", tick.nilai)

        except grpc.RpcError as e:
            print("Gagal:", e.code(), e.details())


if __name__ == "__main__":
    main()
