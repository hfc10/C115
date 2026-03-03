# 🎮 Mini Kahoot via Terminal

Projeto desenvolvido para simular um quiz estilo Kahoot utilizando comunicação via **Sockets TCP** em Python.

O cliente se conecta ao servidor, recebe perguntas sorteadas e ao final recebe a correção com o total de acertos.

---

## 👥 Nome

- Henrique Fonseca de Castro

---

## 📂 Estrutura do Projeto
mini-kahoot/

│

├── server.py → Servidor responsável por enviar as perguntas e corrigir

├── client.py → Cliente que responde o quiz

└── README.md → Documentação do projeto


---

## ⚙️ Requisitos

- Python 3 instalado

Não é necessário instalar bibliotecas externas.

---

## 🚀 Como Executar

### 1️⃣ Iniciar o servidor

Abra um terminal e digite: python server.py

O servidor ficará aguardando conexão na porta 5000.

---

### 2️⃣ Iniciar o cliente

Para iniciar o cliente abra outro terminal e digite: python cliente.py

Digite seu nome e responda às 3 perguntas sorteadas.

---

## 🔄 Funcionamento

1. O cliente informa o nome ao conectar.
2. O servidor sorteia 3 perguntas de um banco com 10 questões.
3. O cliente responde digitando A, B, C ou D.
4. Ao final, o servidor envia:
   - Nome do usuário
   - Total de acertos
   - Correção detalhada por questão.

---

## 🛠 Tecnologias Utilizadas

- Python 3
- Sockets TCP
- Biblioteca `random` (para sorteio das perguntas)

---