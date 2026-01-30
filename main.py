import json
import os

ARQUIVO = "dados.json"

def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)

def cadastrar():
    nome = input("Nome: ")
    idade = input("Idade: ")
    email = input("Email: ")

    pessoa = {
        "nome": nome,
        "idade": idade,
        "email": email
    }

    dados.append(pessoa)
    salvar_dados(dados)
    print("Cadastro realizado com sucesso!")

def listar():
    if not dados:
        print("Nenhum cadastro encontrado.")
        return

    for i, pessoa in enumerate(dados, start=1):
        print(f"{i} - {pessoa['nome']} | {pessoa['email']}")

def menu():
    print("\n1 - Cadastrar pessoa")
    print("2 - Listar cadastros")
    print("0 - Sair")

dados = carregar_dados()

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
