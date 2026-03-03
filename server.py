import socket
import random

HOST = '127.0.0.1'
PORT = 5000

questoes = [
    {
        "questao": "Q. Quem é considerado o pai da computação moderna?\n"
                    "A) Bill Gates\n"
                    "B) Alan Turing\n"
                    "C) Steve Jobs\n"
                    "D) Charles Babbage\n",
        "resposta": "B"
    },
    {
        "questao": "Q. Qual máquina é considerada o primeiro computador eletrônico de grande escala?\n"
                    "A) ENIAC\n"
                    "B) UNIVAC\n"
                    "C) IBM PC\n"
                    "D) Apple I\n",
        "resposta": "A"
    },
    {
        "questao": "Q. Quem criou a Máquina Analítica?\n"
                    "A) Alan Turing\n"
                    "B) John von Neumann\n"
                    "C) Charles Babbage\n"
                    "D) Ada Lovelace\n",
        "resposta": "C"
    },
    {
        "questao": "Q. Quem é considerada a primeira programadora da história?\n"
                    "A) Grace Hopper\n"
                    "B) Ada Lovelace\n"
                    "C) Margaret Hamilton\n"
                    "D) Hedy Lamarr\n",
        "resposta": "B"
    },
    {
        "questao": "Q. Em que década surgiram os primeiros computadores pessoais (PCs)?\n"
                    "A) 1940\n"
                    "B) 1950\n"
                    "C) 1970\n"
                    "D) 1990\n",
        "resposta": "C"
    },
    {
        "questao": "Q. Qual empresa criou o primeiro PC comercialmente bem-sucedido?\n"
                    "A) Apple\n"
                    "B) Microsoft\n"
                    "C) IBM\n"
                    "D) Intel\n",
        "resposta": "C"
    },
    {
        "questao": "Q. Quem desenvolveu o primeiro compilador?\n"
                    "A) Alan Turing\n"
                    "B) Grace Hopper\n"
                    "C) Dennis Ritchie\n"
                    "D) Tim Berners-Lee\n",
        "resposta": "B"
    },
    {
        "questao": "Q. Quem criou a World Wide Web (WWW)?\n"
                    "A) Steve Jobs\n"
                    "B) Bill Gates\n"
                    "C) Tim Berners-Lee\n"
                    "D) Mark Zuckerberg\n",
        "resposta": "C"
    },
    {
        "questao": "Q. Qual linguagem foi criada por Dennis Ritchie?\n"
                    "A) Java\n"
                    "B) Python\n"
                    "C) C\n"
                    "D) Pascal\n",
        "resposta": "C"
    },
    {
        "questao": "Q. Qual componente substituiu as válvulas na segunda geração de computadores?\n"
                    "A) Circuitos integrados\n"
                    "B) Transistores\n"
                    "C) Processadores\n"
                    "D) Chips gráficos\n",
        "resposta": "B"
    }
]

#  Iniciando o servidor
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()

    print("Servidor iniciado...")

    conn, addr = server.accept()
    with conn:
        print(f"Conectado por {addr}")

        nome_usuario = conn.recv(1024).decode()
        responses = [] #vetor para receber as respostas do usuario

        # Sorteia 3 questões diferentes
        questoes_selec = random.sample(questoes, 3)

        # Envia perguntas e recebe as respotas do usuario
        for i, q in enumerate(questoes_selec):
            texto_quest = f"\nQ{i+1}\n{q['questao']}"
            conn.sendall(texto_quest.encode())

            resposta = conn.recv(1024).decode().strip().upper()
            responses.append(resposta)

        # Correção
        pontuacao = 0
        resultado = f"\nResultado final - {nome_usuario}\n"

        ''' verifica a resposta do usuario e compara com a resposta certa
            e envia o resultado final para o cliente
        '''
        for i in range(3):
            correta = questoes_selec[i]["resposta"]
            resposta_usuario = responses[i]

            if resposta_usuario == correta:
                pontuacao += 1

            resultado += (
                f"Q{i+1} (resposta: {resposta_usuario} | correta: {correta})\n"
            )

        resultado += f"\nTotal de acertos: {pontuacao}/3\n"

        conn.sendall(resultado.encode())

print("Servidor encerrado.")