import json
import os

DIRETORIO_BASE = os.path.dirname(os.path.abspath(__file__))
CAMINHO_ARQUIVO_USUARIOS = os.path.join(DIRETORIO_BASE, "dados", "usuarios.json")


def carregar_usuarios():
    try:
        with open(CAMINHO_ARQUIVO_USUARIOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def salvar_usuarios(usuarios):
    os.makedirs(os.path.dirname(CAMINHO_ARQUIVO_USUARIOS), exist_ok=True)
    with open(CAMINHO_ARQUIVO_USUARIOS, "w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, ensure_ascii=False, indent=2)


def exibir_menu():
    print("\n--- Sistema de Cadastro de Usuários ---\n")
    print("1 - Cadastrar usuário:")
    print("2 - Listar usuário:")
    print("3 - Buscar usuário por nome:")
    print("4 - Editar usuário:")
    print("5 - Remover usuário:")
    print("0 - Sair")


def cadastrar_usuario(usuarios):
    print("\n--- Cadastro de Usuário: ---\n")

    while True:
        nome = input("Digite o seu nome: ").strip()
        if nome:
            break
        else:
            print("ERRO: o nome não pode ser vazio.")

    while True:
        try:
            idade = int(input("Digite a sua idade: "))
            if idade > 0:
                break
            else:
                print("ERRO: digite um número positivo.")
        except ValueError:
            print("ERRO: digite um número válido para a idade.")

    while True:
        email = input("Digite o seu e-mail: ").strip()
        if "@" in email and "." in email:
            break
        else:
            print("ERRO: e-mail inválido. Tente novamente.")

    usuarios.append(
        {
            "nome": nome,
            "idade": idade,
            "e-mail": email,
        }
    )
    salvar_usuarios(usuarios)
    print("\nUsuário cadastrado com êxito!")


def listar_usuarios(usuarios):
    print("\n--- Lista de Usuários: ---")

    if not usuarios:
        print("Nenhum usuário cadastrado!")
        return

    for indice, usuario in enumerate(usuarios, start=1):
        print(
            f"{indice}. Nome: {usuario['nome']} | "
            f"Idade: {usuario['idade']} | "
            f"E-mail: {usuario['e-mail']}"
        )


def buscar_usuario(usuarios):
    print("\n--- Buscar usuário por nome: ---")

    if not usuarios:
        print("Nenhum usuário cadastrado!")
        return

    while True:
        nome_buscado = input("Digite o nome do usuário ou parte dele: ").strip().lower()
        if nome_buscado:
            break
        else:
            print("ERRO: o nome não pode ser vazio")

    encontrados = []

    for usuario in usuarios:
        if nome_buscado in usuario["nome"].lower():
            encontrados.append(usuario)

    if not encontrados:
        print("Nenhum usuário com esse nome cadastrado!")
        return

    print("\n --- Usuários encontrados: ---")
    for indice, usuario in enumerate(encontrados, start=1):
        print(
            f"{indice}. Nome: {usuario['nome']} | "
            f"Idade: {usuario['idade']} | "
            f"E-mail: {usuario['e-mail']}"
        )


def editar_usuario(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado!")
        return

    def campo_nome(usuario):
        while True:
            novo_nome = input("Digite o novo nome: ").strip()
            if novo_nome:
                usuario["nome"] = novo_nome
                return
            print("ERRO: o nome não pode ser vazio.")

    def campo_idade(usuario):
        while True:
            try:
                nova_idade = int(input("Digite a nova idade: "))
            except ValueError:
                print("ERRO: digite um número válido para a idade.")
                continue
            if nova_idade > 0:
                usuario["idade"] = nova_idade
                return
            print("ERRO: digite um número positivo.")

    def campo_email(usuario):
        while True:
            novo_email = input("Digite o novo e-mail: ").lower().strip()
            if "@" in novo_email and "." in novo_email:
                usuario["e-mail"] = novo_email
                return
            print("\nERRO: e-mail inválido. Tente novamente.")

    while True:
        listar_usuarios(usuarios)

        try:
            indice = int(input("\nDigite o índice do usuário que deseja editar: "))
        except ValueError:
            print("ERRO: digite um número inteiro.")
            continue

        if not 1 <= indice <= len(usuarios):
            print(f"ERRO: digite um valor entre 1 e {len(usuarios)}.")
            continue

        usuario = usuarios[indice - 1]

        campo = (
            input("Digite o campo que deseja editar (nome/idade/email/tudo): ")
            .lower()
            .strip()
        )
        match campo:
            case "nome":
                campo_nome(usuario)
            case "idade":
                campo_idade(usuario)
            case "email":
                campo_email(usuario)
            case "tudo":
                campo_nome(usuario)
                campo_idade(usuario)
                campo_email(usuario)
            case _:
                print("\nERRO: opção inexistente.")
                continue

        salvar_usuarios(usuarios)
        print(
            f"\n{indice}. Nome: {usuario['nome']} | "
            f"Idade: {usuario['idade']} | "
            f"E-mail: {usuario['e-mail']}"
        )

        if input("\nDeseja editar mais algum usuário? (s/n) ").lower().strip() != "s":
            break

    print("Encerrando edição...")


def remover_usuario(usuarios):
    print("\n--- Remover Usuários: ---")

    if not usuarios:
        print("Nenhum usuário cadastrado!")
        return

    listar_usuarios(usuarios)

    while True:
        try:
            indice = int(input("\nDigite o número do índice do usuário: "))

            if 1 <= indice <= len(usuarios):
                usuario_removido = usuarios.pop(indice - 1)
                salvar_usuarios(usuarios)
                print(
                    f"\nUsuário: {usuario_removido['nome']} | "
                    f"Idade: {usuario_removido['idade']} | "
                    f"E-mail: {usuario_removido['e-mail']} removido com êxito!"
                )
                break
            else:
                print("ERRO: número inválido. Escolha um número da lista.")
                listar_usuarios(usuarios)

        except ValueError:
            print("ERRO: digite um número válido.")
            listar_usuarios(usuarios)


def main():
    usuarios = carregar_usuarios()

    while True:
        exibir_menu()

        try:
            opcao = int(input("\nEscolha a opção desejada: "))
        except ValueError:
            print("\nERRO: entrada inválida. Digite um número válido.")
            continue

        match opcao:
            case 1:
                cadastrar_usuario(usuarios)
            case 2:
                listar_usuarios(usuarios)
            case 3:
                buscar_usuario(usuarios)
            case 4:
                editar_usuario(usuarios)
            case 5:
                remover_usuario(usuarios)
            case 0:
                print("\nEncerrando o sistema...")
                break
            case _:
                print("\nERRO: opção inexistente.")


if __name__ == "__main__":
    main()
