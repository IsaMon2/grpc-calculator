import grpc

import calculator_pb2
import calculator_pb2_grpc


channel = grpc.insecure_channel('localhost:50051')

stub = calculator_pb2_grpc.CalculatorServiceStub(channel)


while True:

    print("\n===== CALCULADORA gRPC =====")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Potência")
    print("6 - Raiz Quadrada")
    print("7 - Soma Stream")
    print("8 - Tabuada")
    print("9 - Média Móvel")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":

        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))

        resposta = stub.Somar(
            calculator_pb2.DoisNumeros(
                numero1=n1,
                numero2=n2
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "2":

        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))

        resposta = stub.Subtrair(
            calculator_pb2.DoisNumeros(
                numero1=n1,
                numero2=n2
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "3":

        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))

        resposta = stub.Multiplicar(
            calculator_pb2.DoisNumeros(
                numero1=n1,
                numero2=n2
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "4":

        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))

        resposta = stub.Dividir(
            calculator_pb2.DoisNumeros(
                numero1=n1,
                numero2=n2
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "5":

        base = float(input("Base: "))
        expoente = float(input("Expoente: "))

        resposta = stub.CalcularPotencia(
            calculator_pb2.PotenciaRequest(
                base=base,
                expoente=expoente
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "6":

        numero = float(input("Número: "))

        resposta = stub.CalcularRaizQuadrada(
            calculator_pb2.NumeroRequest(
                numero=numero
            )
        )

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "7":

        quantidade = int(input("Quantos números deseja enviar? "))

        def gerar_numeros():

            for i in range(quantidade):

                numero = float(input(f"Número {i+1}: "))

                yield calculator_pb2.NumeroRequest(
                    numero=numero
                )

        resposta = stub.SomarStream(gerar_numeros())

        print(resposta.mensagem)
        print("Resultado:", resposta.resultado)

    elif opcao == "8":

        numero = float(input("Digite o número da tabuada: "))

        respostas = stub.GerarTabuada(
            calculator_pb2.NumeroRequest(
                numero=numero
            )
        )

        for resposta in respostas:
            print(resposta.mensagem)

    elif opcao == "9":

        quantidade = int(input("Quantos números enviar? "))

        def gerar_numeros():

            for i in range(quantidade):

                numero = float(input(f"Número {i+1}: "))

                yield calculator_pb2.NumeroRequest(
                    numero=numero
                )

        respostas = stub.CalcularMediaMovel(gerar_numeros())

        for resposta in respostas:
            print(resposta.mensagem)

    elif opcao == "0":

        print("Encerrando...")
        break

    else:
        print("Opção inválida")