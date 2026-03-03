import socket

HOST = '127.0.0.1'
PORT = 5000

#conectando o cliente ao servidor
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

nome_usuario = input("Digite seu nome: ")
client.sendall(nome_usuario.encode())

# Recebe as perguntas e envia a reposta do usuario
for _ in range(3):
    questao = client.recv(1024).decode()
    print("\n" + questao)

    resposta = input("Sua resposta (A/B/C/D): ")
    client.sendall(resposta.encode())

    # Recebe resultado final
resultado = client.recv(4096).decode()
print(resultado)

client.close()