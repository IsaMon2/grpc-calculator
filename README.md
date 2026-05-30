# 🧮 Calculadora Distribuída com gRPC

## 📌 Sobre o Projeto

Este projeto foi desenvolvido para a disciplina de Sistemas Distribuídos e tem como objetivo implementar uma calculadora distribuída utilizando gRPC. O sistema é composto por um servidor responsável pelo processamento das operações matemáticas e clientes que realizam requisições remotamente.
A comunicação entre cliente e servidor é realizada através do framework gRPC utilizando Protocol Buffers (protobuf).

---

## 🚀 Tecnologias Utilizadas

- Python 3
- gRPC
- Protocol Buffers (Proto3)
- Git
- GitHub

---

## 📂 Estrutura do Projeto

```text
grpc-calculator/
│
├── calculator.proto
├── calculator_pb2.py
├── calculator_pb2_grpc.py
├── server.py
├── client.py
└── README.md
```

---

## ⚙️ Funcionalidades

### Operações Unary

- Soma
- Subtração
- Multiplicação
- Divisão
- Potenciação
- Raiz Quadrada

### Operações Streaming

#### Client Streaming

- Soma de múltiplos números enviados pelo cliente.

#### Server Streaming

- Geração da tabuada de um número.

#### Bidirectional Streaming

- Cálculo de média móvel em tempo real.

---

## 📥 Instalação

Clone o repositório:

```bash
git clone https://github.com/IsaMon2/grpc-calculator.git
```

Entre na pasta:

```bash
cd grpc-calculator
```

Instale as dependências:

```bash
pip install grpcio grpcio-tools
```

---

## ▶️ Executando o Servidor

No terminal execute:

```bash
python server.py
```

Saída esperada:

```text
Servidor iniciado...
```

---

## 💻 Executando o Cliente

Abra outro terminal e execute:

```bash
python client.py
```

O menu interativo será exibido para que o usuário escolha as operações desejadas.

---

## 📊 Testes Realizados

Foram realizados testes de:

- Operações matemáticas básicas.
- Operações avançadas.
- Streaming de dados.
- Comunicação entre servidor e múltiplos clientes.
- Tratamento de erros (como divisão por zero).

---

## 🎯 Objetivo da Atividade

Desenvolver uma aplicação distribuída utilizando gRPC, aplicando conceitos de:

- RPC (Remote Procedure Call)
- Comunicação Cliente-Servidor
- Streaming de Dados
- Sistemas Distribuídos
- Protocol Buffers

---

## 👩‍💻 Autora

**Isabella Monsalles Barbosa**

Estudante de Desenvolvimento de Sistemas – ETEC Jorge Street.

GitHub: https://github.com/IsaMon2
