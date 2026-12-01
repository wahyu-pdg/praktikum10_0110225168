
import time
from concurrent import futures

import grpc
import kalkulator_pb2
import kalkulator_pb2_grpc


class KalkulatorServicer(kalkulator_pb2_grpc.KalkulatorServicer):

    def Tambah(self, request, context):
        return kalkulator_pb2.TambahReply(
            hasil=request.a + request.b
        )

    def Kali(self, request, context):
        return kalkulator_pb2.TambahReply(
            hasil=request.a * request.b
        )

    def HitungMundur(self, request, context):
        for i in range(request.mulai, -1, -1):
            yield kalkulator_pb2.Tick(nilai=i)
            time.sleep(0.5)


def main():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=4)
    )

    kalkulator_pb2_grpc.add_KalkulatorServicer_to_server(
        KalkulatorServicer(), server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("gRPC server berjalan di port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    main()
