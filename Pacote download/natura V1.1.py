import string
import random
# ------------------- Funções -------------------

def cadastro():
    print("\n<--- Cadastro Natura --->")
    
    email = input("Digite seu email: ").lower().strip()
    sugerir = input("Deseja uma sugestão de senha? ").lower().strip()

    if sugerir in ["sim", "s"]:
        caractere = string.ascii_letters + string.digits
        senha_lista = random.choices(caractere, k=8)
        random.shuffle(senha_lista)
        senha = ''.join(senha_lista)
        print("Senha sugerida:", senha)
        senha_auto = True
    else:
        senha = input("Crie uma senha: ").strip()
        senha_auto = False   

    nome = input("Digite seu nome: ").capitalize().strip()
    idade = input("Digite sua idade: ").strip()

    usuario = {
        "senha_automatica": senha_auto,
        "nome": nome,
        "Idade": idade,
        "Email": email,
        "Senha": senha
    }

    print(f"Cadastro do usuário {usuario['nome']} realizado com sucesso!")
    return usuario



def login(usuario):
    print("\n<--- Login Natura --->")
    email_login = input("Digite o email cadastrado: ")
    senha_login = input("Digite a senha cadastrada: ")

    if email_login == usuario["Email"] and senha_login == usuario["Senha"]:
        print(f"Login realizado com sucesso! Bem-vindo(a), {usuario['nome']}!")
        return True
    else:
        print("Email ou senha incorretos!")
        return False


def menu():
    lista_cupons = []
    pontos = 0

    while True:
        print("\n<--- Menu Natura --->")
        print("1 - Cadastrar cupom")
        print("2 - Ver meu desconto")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cupom = input("Digite o cupom: ")
            lista_cupons.append(cupom)
            pontos += 3
            print(f"Cupom cadastrado! Pontos acumulados: {pontos}")

        elif opcao == "2":
            valor_produto = float(input("Digite o valor do produto desejado: "))
            desconto = valor_produto * 5 / 100
            print(f"Você possui R${desconto:.2f} de desconto disponível!")

        elif opcao == "3":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida. Tente novamente.")

# ------------------- Fluxo Principal -------------------

print("Olá, bem-vindo(a) ao sistema de pontos da Natura!")
primeiro_contato = input("Possui cadastro? [SIM/NÃO] ").upper().strip()

dados_usuario = None

if primeiro_contato == "NÃO":
    dados_usuario = cadastro()
elif primeiro_contato == "SIM":
    dados_usuario = cadastro()
else:
    print("Resposta inválida. Reinicie o programa.")
    exit()

if dados_usuario:
    login_sucesso = login(dados_usuario)
    if login_sucesso:
        menu()
