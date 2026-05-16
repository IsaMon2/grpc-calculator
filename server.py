from concurrent import futures
import grpc
import math
import time

import calculator_pb2
import calculator_pb2_grpc


class CalculatorServicer(calculator_pb2_grpc.CalculatorServiceServicer):

    def Somar(self, request, context):
        resultado = request.numero1 + request.numero2

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Soma realizada"
        )

    def Subtrair(self, request, context):
        resultado = request.numero1 - request.numero2

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Subtração realizada"
        )

    def Multiplicar(self, request, context):
        resultado = request.numero1 * request.numero2

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Multiplicação realizada"
        )

    def Dividir(self, request, context):

        if request.numero2 == 0:
            return calculator_pb2.Resultado(
                resultado=0,
                mensagem="Erro: divisão por zero"
            )

        resultado = request.numero1 / request.numero2

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Divisão realizada"
        )

    def CalcularPotencia(self, request, context):

        resultado = request.base ** request.expoente

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Potência calculada"
        )

    def CalcularRaizQuadrada(self, request, context):

        if request.numero < 0:
            return calculator_pb2.Resultado(
                resultado=0,
                mensagem="Não existe raiz negativa"
            )

        resultado = math.sqrt(request.numero)

        return calculator_pb2.Resultado(
            resultado=resultado,
            mensagem="Raiz calculada"
        )

    # CLIENT STREAMING
    def SomarStream(self, request_iterator, context):

        soma = 0

        for numero in request_iterator:
            soma += numero.numero

        return calculator_pb2.Resultado(
            resultado=soma,
            mensagem="Soma total do stream"
        )

    # SERVER STREAMING
    def GerarTabuada(self, request, context):

        numero = request.numero

        for i in range(1, 11):

            resultado = numero * i

            yield calculator_pb2.Resultado(
                resultado=resultado,
                mensagem=f"{numero} x {i} = {resultado}"
            )

            time.sleep(0.5)

    # BIDIRECTIONAL STREAMING
    def CalcularMediaMovel(self, request_iterator, context):

        numeros = []

        for numero in request_iterator:

            numeros.append(numero.numero)

            media = sum(numeros) / len(numeros)

            yield calculator_pb2.Resultado(
                resultado=media,
                mensagem=f"Média atual: {media}"
            )


def serve():

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    calculator_pb2_grpc.add_CalculatorServiceServicer_to_server(
        CalculatorServicer(),
        server
    )

    server.add_insecure_port('[::]:50051')

    server.start()

    print("Servidor rodando na porta 50051...")

    server.wait_for_termination()


if __name__ == '__main__':
    serve()